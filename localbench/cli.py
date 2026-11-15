"""CLI: doctor / list / run / report."""
from __future__ import annotations

import argparse
import json
import os
import sys

from . import __version__
from .client import LLMClient
from .config import DEFAULT_MODELS_PATH, ConfigError, load_models, load_settings
from .mini_repos import SUITE
from .report import write_markdown
from .tasks import TASKS, categories as task_categories


LAYERS = ["speed", "quality", "swe"]


def _liczba_jobs(tekst: str) -> int:
    """Walidator `--jobs`: dodatnia liczba całkowita.

    Bez tego `--jobs 0` i `--jobs -1` przechodziły przez parser bez słowa,
    a `run_quality` normalizowało je po cichu do 1 (`max(1, ...)`). Użytkownik
    był przekonany, że puścił przebieg równoległy, dostawał sekwencyjny
    i nie miał o tym żadnej informacji.
    """
    try:
        wartosc = int(tekst)
    except ValueError:
        raise argparse.ArgumentTypeError(f"--jobs wymaga liczby całkowitej, jest {tekst!r}")
    if wartosc < 1:
        raise argparse.ArgumentTypeError(
            f"--jobs musi być >= 1 (jest {wartosc}). Dla przebiegu sekwencyjnego "
            f"użyj --jobs 1 albo pomiń flagę.")
    return wartosc


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="localbench",
        description="Benchmark lokalnych modeli LLM na llama-server: wydajność, jakość, mini-SWE.",
    )
    p.add_argument("--version", action="version", version=f"localbench {__version__}")
    # opcje wspolne - dzialaja zarowno przed, jak i po nazwie podkomendy
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--models-file", default=argparse.SUPPRESS, help="ścieżka do models.yaml")
    common.add_argument("--settings-file", default=argparse.SUPPRESS, help="opcjonalny plik settings.yaml")

    p.add_argument("--models-file", default=DEFAULT_MODELS_PATH, help="ścieżka do models.yaml")
    p.add_argument("--settings-file", default=None, help="opcjonalny plik settings.yaml")
    sub = p.add_subparsers(dest="command", required=True)

    # ---------------------------------------------------------------- doctor
    d = sub.add_parser("doctor", parents=[common], help="sprawdź, czy serwery modeli odpowiadają i co raportują")
    d.add_argument("--only", nargs="*", action="extend", help="tylko wskazane modele")
    d.add_argument("--json", action="store_true", help="wynik jako JSON")

    # ------------------------------------------------------------------ list
    ls = sub.add_parser("list", parents=[common], help="pokaż modele z models.yaml, zadania jakości i repozytoria mini-SWE")
    ls.add_argument("--tasks", action="store_true", help="szczegóły zadań jakości")

    # ------------------------------------------------------------------- run
    r = sub.add_parser("run", parents=[common], help="uruchom benchmark")
    r.add_argument("--only", nargs="*", action="extend",
                   help="nazwy modeli z models.yaml (domyślnie wszystkie)")
    # `action="extend"` + `default=None`: powtorzona flaga DOKLADA warstwy, a nie
    # nadpisuje poprzednia. `default=None` (a nie LAYERS!) jest konieczne, bo
    # `extend` dopisuje do wartosci domyslnej — `--layers speed` daloby
    # ["speed", "quality", "swe"]. Domyslne warstwy ustawiamy nizej, po parsowaniu.
    r.add_argument("--layers", nargs="+", choices=LAYERS, action="extend", default=None,
                   help="warstwy do uruchomienia (domyślnie wszystkie)")
    r.add_argument("--output", default=None, help="katalog na wyniki (domyślnie ./results)")
    r.add_argument("--speed-runs", type=int, default=5, help="liczba powtórzeń pomiaru szybkości (domyślnie 5)")
    r.add_argument("--speed-prompt", choices=["krotki", "sredni", "dlugi-prefill"], default=None,
                   help="tylko jeden wariant promptu wydajnościowego")
    r.add_argument("--domain", "--category", dest="category", nargs="*", action="extend",
                   choices=task_categories(),
                   help="dziedziny zadań jakości (np. kod debug matematyka polski csharp)")
    r.add_argument("--task", nargs="*", action="extend", help="konkretne zadania jakości (klucze)")
    r.add_argument("--cs-compile", action="store_true",
                   help="testy C#: realna kompilacja przez `dotnet` (domyślnie ocena statyczna)")
    r.add_argument("--cs-only", action="store_true", help="skrót: tylko dziedzina csharp")
    r.add_argument("--repos", nargs="*", action="extend", choices=[r.name for r in SUITE],
                   help="repozytoria mini-SWE")
    r.add_argument("--swe-steps", type=int, default=None, help="budżet kroków agenta (domyślnie 12)")
    r.add_argument("--temperature", type=float, default=None, help="nadpisz temperature")
    r.add_argument("--seed", type=int, default=None, help="nadpisz seed")
    r.add_argument("--dry-run", action="store_true", help="pokaż plan bez wykonywania zapytań")
    r.add_argument("--continue-on-errors", action="store_true",
                   help="nie przerywaj serii po 3 kolejnych błędach serwera (domyślnie przerywa, by nie tracić czasu)")
    r.add_argument("--max-tokens-cap", type=int, default=None,
                   help="twardy limit długości odpowiedzi modelu (domyślnie z settings.yaml: 1024)")
    r.add_argument("-v", "--verbose", action="store_true")
    r.add_argument("-q", "--quiet", action="store_true",
                   help="bez linii postępu (tylko podsumowanie)")
    r.add_argument("--no-color", action="store_true",
                   help="wyłącz kolory w logu postępu (przydatne przy zapisie do pliku)")
    r.add_argument("--no-shuffle", action="store_true",
                   help="zostaw kolejność zadań z rejestru (dziedzinami) zamiast "
                        "przemieszać je tak, by koszt był równo rozłożony. "
                        "Przydatne do porównania z dawnymi przebiegami")
    r.add_argument("--shuffle-seed", type=int, default=42, metavar="S",
                   help="ziarno przemieszania (domyślnie 42 = ten sam plan przy każdym "
                        "przebiegu; ta sama wartość daje identyczną kolejność)")
    r.add_argument("--jobs", "-j", type=_liczba_jobs, default=None, metavar="N",
                   help="ile zapytań wysyłać NARAZ do serwera (domyślnie 1 = po kolei). "
                        "Przyspiesza przebieg, ale zaniża tok/s i TTFT — do pomiaru "
                        "wydajności używaj warstwy speed (zawsze pojedynczo)")

    # ------------------------------------------------------------- autobench
    ab = sub.add_parser("autobench", parents=[common],
                        help="znajdź GGUF-y w katalogu, uruchom llama-server, przetestuj każdy, zamknij, zrób raport")
    ab.add_argument("--models-dir", required=True,
                    help=r"katalog z modelami, przeszukiwany rekurencyjnie (np. C:\Users\Archilmstudio\models)")
    ab.add_argument("--llama-server", default=None,
                    help=r"ścieżka do llama-server.exe (domyślnie szukane w PATH i typowych lokalizacjach)")
    ab.add_argument("--base-args", default="-ngl 99 -ncmoe 40 -fa 1 -b 4096 -ub 2048 -c 49152 -t 6",
                    help="sprawdzone flagi serwera — używane bez zmian dla modeli MoE")
    ab.add_argument("--layers", nargs="+", choices=LAYERS, action="extend", default=None,
                    help="warstwy do uruchomienia (domyślnie wszystkie)")
    ab.add_argument("--output", default=None, help="katalog wyników (domyślnie ./results)")
    ab.add_argument("--only", nargs="*", action="extend", help="tylko te pliki/nazwy modeli")
    ab.add_argument("--limit", type=int, default=None, help="przetestuj tylko N pierwszych modeli")
    ab.add_argument("--threads", type=int, default=None,
                    help="-t dla modeli gęstych (u Ciebie 6 = liczba P-cores; domyślnie wykrywane)")
    ab.add_argument("--ctx", type=int, default=None, help="-c dla modeli gęstych (domyślnie 16384)")
    ab.add_argument("--timeout", type=int, default=600, help="ile czekać na start serwera [s]")
    ab.add_argument("--extra-server-args", nargs="*", action="extend", default=[],
                    help="dodatkowe flagi dla każdego serwera")
    ab.add_argument("--keep-servers", action="store_true", help="nie zamykaj serwerów po testach")
    ab.add_argument("--restart-loaded", action="store_true",
                    help="restartuj też modele już uruchomione (domyślnie podpinamy się bez restartu)")
    ab.add_argument("--dry-run", action="store_true", help="pokaż plan (wykryte modele + flagi) bez uruchamiania")
    ab.add_argument("--bench-args", nargs=argparse.REMAINDER, default=[],
                    help="argumenty przekazywane do `localbench run` (np. --speed-runs 3)")
    ab.add_argument("-v", "--verbose", action="store_true")

    # --------------------------------------------------------------- answers
    an = sub.add_parser("answers", parents=[common],
                        help="raport szczegółowy: odpowiedzi modeli i poprawne odpowiedzi per test")
    an.add_argument("json_file", help="plik bench-*.json")
    an.add_argument("--out", default=None, help="docelowy plik .md (domyślnie obok JSON)")
    an.add_argument("--csv", default=None, help="docelowy plik .csv")
    an.add_argument("--only-wrong", action="store_true", help="tylko testy, w których model się pomylił")
    an.add_argument("--errors-only", action="store_true",
                    help="tylko zadania z błędem infrastruktury (serwer padł/timeout) — lista do dokończenia")
    an.add_argument("--max-answer", type=int, default=1200, help="limit znaków odpowiedzi w raporcie")

    # --------------------------------------------------------------- sandbox
    sb = sub.add_parser("sandbox", parents=[common],
                        help="test piaskownicy: sprawdza izolację kodu z odpowiedzi modelu")
    sb.add_argument("--json", action="store_true", help="wynik jako JSON")

    # ----------------------------------------------------------------- merge
    rs = sub.add_parser("resume", parents=[common],
                        help="dołącz brakujące zadania z późniejszego przebiegu do istniejącego wyniku")
    rs.add_argument("base", help="plik JSON z niepełnym przebiegiem (np. po awarii serwera)")
    rs.add_argument("patch", nargs="+", help="plik(i) JSON z dokończonymi zadaniami")
    rs.add_argument("--out", required=True, help="docelowy scalony plik JSON")
    rs.add_argument("--report", default=None, help="opcjonalnie: wygeneruj też raport Markdown")
    rs.add_argument("--allow-legacy", action="store_true",
                    help="pozwól dołączyć plik sprzed #86 (bez RunSpecu) do wyniku, który RunSpec ma "
                         "— domyślnie zabronione, bo to mieszanie historycznego artefaktu z pomiarem")

    mg = sub.add_parser("merge", parents=[common], help="scal kilka plików bench-*.json w jeden raport")
    mg.add_argument("json_files", nargs="+", help="pliki JSON z wynikami")
    mg.add_argument("--out", default=None, help="docelowy plik .md (domyślnie ./results/scalony.md)")
    mg.add_argument("--json-out", default=None, help="opcjonalny scalony plik JSON")

    # ---------------------------------------------------------------- report
    rp = sub.add_parser("report", parents=[common], help="wygeneruj raport Markdown z pliku wyników JSON")
    rp.add_argument("json_file", help="plik bench-*.json")
    rp.add_argument("--out", default=None, help="docelowy plik .md")

    return p


# --------------------------------------------------------------------- doctor
def cmd_doctor(args) -> int:
    try:
        models = load_models(args.models_file)
    except ConfigError as exc:
        print(f"BŁĄD konfiguracji: {exc}")
        return 2
    if args.only:
        models = [m for m in models if m.name in args.only]
        missing = set(args.only) - {m.name for m in models}
        if missing:
            print(f"BŁĄD: nie ma modeli o nazwach: {sorted(missing)}")
            return 2
    try:
        settings = load_settings(args.settings_file)
    except ConfigError as exc:
        # `load_models()` wyzej jest w try/except, ale `load_settings()` NIE bylo:
        # zly `settings.yaml` dawal surowy `ConfigError` + rc=1 dokladnie w komendzie,
        # ktorej zadaniem jest diagnoza konfiguracji.
        print(f"BŁĄD konfiguracji: {exc}")
        return 2

    # ZALEŻNOŚCI ZADAŃ — zanim ruszy przebieg (B.2k4).
    # `dane-pandas-*` wymagają pandas wprost w `test_code`. Gdy pakietu nie ma,
    # zadania kończą się `ModuleNotFoundError` i zerem, które wygląda jak
    # porażka modelu. Lepiej powiedzieć to PRZED przebiegiem niż po.
    import importlib.util as _ilu

    from .quality import _ZALEZNOSCI_SRODOWISKA as _ZAL

    braki = [m for m in _ZAL if _ilu.find_spec(m) is None]
    if braki:
        print(f"UWAGA: brak pakietów wymaganych przez zadania: {', '.join(braki)}")
        print(f"       zainstaluj: pip install {' '.join(braki)}")
        print("       bez nich zadania ich wymagające zostaną POMINIĘTE jako "
              "błąd infrastruktury, nie policzone jako zera modelu")
        print()

    report = []
    ok_count = 0
    approx_count = 0
    for model in models:
        client = LLMClient(model.base_url, model.api_key, timeout=min(settings.timeout_s, 60))
        health = client.health(wait_s=5)
        healthy = bool(health) and str(health).startswith("ok")
        info = client.server_info() if healthy else {}
        entry = {"name": model.name, "base_url": model.base_url, "health": health, "server": info}
        # test generacji
        if healthy:
            try:
                # sprawdzamy też, czy serwer wspiera czyszczenie kontekstu między zadaniami
                reset_info = client.reset_context()
                entry["context_reset"] = {
                    "supported": bool(reset_info.get("slots_erased") or reset_info.get("cache_reset")),
                    "methods": reset_info.get("methods", []),
                    "unsupported": reset_info.get("unsupported"),
                }
                resp = client.chat(
                    model.served_model_name,
                    [{"role": "user", "content": "Odpowiedz dokładnie: pong"}],
                    max_tokens=16, temperature=0.0, stream=True,
                )
                entry["probe"] = {
                    "ok": True,
                    "text": resp.text.strip()[:120],
                    "timings_present": bool(resp.raw_meta.get("timings")),
                    "throughput_source": resp.raw_meta.get("throughput_source"),
                    "decode_tps": resp.decode_tps,
                }
                if resp.raw_meta.get("timings"):
                    ok_count += 1
                elif resp.decode_tps is not None:
                    # serwer OpenAI-compatible (np. LM Studio): tok/s liczone z zegara
                    approx_count += 1
            except Exception as exc:
                # LLMError bywa rzucany bez messages — pokaż typ, żeby nie było "None"
                entry["probe"] = {"ok": False, "error": str(exc) or type(exc).__name__}
        report.append(entry)

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for e in report:
            healthy = bool(e["health"]) and str(e["health"]).startswith("ok")
            mark = "OK " if healthy else "FAIL"
            print(f"[{mark}] {e['name']}  ({e['base_url']})")
            if healthy:
                s = e["server"]
                print(f"        model: {s.get('model_path') or s.get('served_models')}")
                lm = {m["id"]: m for m in (s.get("lmstudio_models") or [])}
                loaded = [i for i, m in lm.items() if m.get("state") == "loaded"]
                if loaded:
                    n_ctx = lm[loaded[0]].get("n_ctx")
                    print(f"        LM Studio: wczytany '{loaded[0]}', kontekst {n_ctx}")
                print(f"        n_ctx: {s.get('n_ctx')}  sloty: {s.get('total_slots')}  build: {s.get('build')}")
                ctx = e.get("context_reset") or {}
                if ctx.get("supported"):
                    print(f"        czyszczenie kontekstu: TAK ({', '.join(ctx['methods'][:2])})")
                else:
                    print("        czyszczenie kontekstu: NIE — serwer nie ma /slots ani działającego "
                          "/completion; używam tylko cache_prompt=false")
                    if ctx.get("unsupported"):
                        print(f"          powód: {ctx['unsupported'][:100]}")
                    print("          znaczenie: każde zadanie to nowa rozmowa (bez historii), ale KV cache "
                          "może zostać — porównania między modelami pozostają uczciwe")
                probe = e.get("probe") or {}
                if probe.get("ok"):
                    print(f"        próbka: {probe['text']!r}")
                    if probe["timings_present"]:
                        print("        timings: są (natywne, z silnika)")
                    else:
                        src = probe.get("throughput_source") or "niedostępne"
                        approx = f" (≈{probe['decode_tps']:.1f} tok/s)" if probe.get("decode_tps") else ""
                        print(f"        timings: BRAK natywnych — tok/s: {src}{approx}")
                else:
                    print(f"        !!! generacja nie działa: {probe.get('error')}")
            else:
                port = e["base_url"].rsplit(":", 1)[-1]
                print(f"        serwer nie odpowiada. Start: llama-server -m <model.gguf> --port {port}")
        print()
        if approx_count:
            print(f"Modele OpenAI-compatible (np. LM Studio): {approx_count} — "
                  f"tok/s szacowane z zegara, nie mierzone przez silnik.")
        # kompilatory dla zadań C/C++/Java — brak = te zadania są pomijane, nie zerowane
        try:
            from .native import toolchain_status

            st = toolchain_status()
            try:
                from .native_ext import toolchain_status as ext_status

                ext = ext_status()
                for name, info in ext.items():
                    st[name] = info
            except ImportError:
                # modul opcjonalny (PostgreSQL/Kotlin) — brak NIE jest bledem,
                # po prostu nie pokazujemy tych dwoch pozycji
                pass
            # pokazujemy RÓWNIEŻ, jakim kompilatorem — GCC (wspólny Windows/Linux),
            # clang czy MSVC (fallback, wymaga vcvarsall)
            def _opis(n, v):
                fl = v.get("flavour")
                return f"{n.upper()} ({fl})" if fl else n.upper()

            have = [_opis(n, v) for n, v in st.items() if v["ok"]]
            miss = [n.upper() for n, v in st.items() if not v["ok"]]
            if miss:
                print(f"Kompilatory: {', '.join(have) or 'brak'} | BRAK: {', '.join(miss)} — "
                      f"zadania tych języków będą pomijane (nie zerowane).")
            else:
                print(f"Kompilatory: {', '.join(have)} — języki wykonywane realnie "
                      f"(kompilacja / prawdziwy PostgreSQL).")
            # MinGW pobrany do tools/ a nieobecny w PATH: gcc DZIAŁA, ale uruchomienie
            # skompilowanego programu kończyło się oknem „libstdc++-6.dll was not found”.
            # Mówimy to tutaj, bo to jedyne miejsce, gdzie użytkownik tego szuka.
            from .native import sprawdz_narzedzia_lokalne

            lokal = sprawdz_narzedzia_lokalne()
            if lokal.get("listdir_ok") is False:
                print(f"MinGW: nie udało się sprawdzić bibliotek w tools/mingw64/bin "
                      f"({lokal.get('listdir_blad')}).")
                print("       Sprawdź uprawnienia katalogu albo uruchom ponownie — bez tego "
                      "nie wiadomo, czy brakuje bibliotek DLL.")
            elif lokal.get("mingw_dir") and not lokal.get("w_path"):
                braki = lokal.get("brakujace_dll") or []
                print("MinGW: pobrany do tools/mingw64, ale NIE MA go w PATH — kompilacja działa, "
                      "uruchomienie korzysta z flagi -static"
                      + (f"; brakuje też bibliotek: {', '.join(braki)}" if braki else "") + ".")
                print("       Aby uniknąć okien „libstdc++-6.dll was not found”, dodaj "
                      "tools\\mingw64\\bin do PATH albo uruchom "
                      "`python tools\\przygotuj_narzedzia.py`.")
        except Exception as exc:                      # noqa: BLE001
            # Sekcja MUSI byc odporna (diagnostyka nie moze wywalic `doctor`), ale NIE
            # moze znikac po cichu: na Windows wlasnie tutaj jest ostrzezenie o braku
            # libstdc++-6.dll. Cichy `pass` oznaczal, ze uzytkownik widzi "Gotowe do
            # benchmarku" i zero informacji o tym, ze kompilatory nie zostaly sprawdzone.
            print(f"!!! nie udało się sprawdzić kompilatorów: {type(exc).__name__}: {exc}")
            print("    zadania C/C++/Java mogą być w tym przebiegu pomijane")
        # które dziedziny będą oceniane statycznie (bez uruchomienia odpowiedzi)
        try:
            from .tasks import TASKS, DOMAINS
            per_dom: dict[str, list[int]] = {}
            for t in TASKS:
                licznik = per_dom.setdefault(t.domain, [0, 0])
                licznik[1] += 1
                if "statyczna" in (t.tags or []):
                    licznik[0] += 1
            pelne = sorted(d for d, (s, n) in per_dom.items() if s == n)
            mieszane = sorted(d for d, (s, n) in per_dom.items() if 0 < s < n)
            # LICZBA MUSI ODPOWIADAĆ LIŚCIE. Wcześniej w nagłówku stało 681
            # (wszystkie zadania statyczne, 54 dziedziny), a po dwukropku
            # wymieniano tylko 24 dziedziny CAŁKOWICIE statyczne — razem 435
            # zadań. Pozostałe 246 (statyczne w dziedzinach mieszanych) nie
            # było nigdzie policzone, więc czytelnik dostawał listę, do której
            # liczba nie pasuje.
            n_pelne = sum(per_dom[d][1] for d in pelne)
            n_miesz_static = sum(per_dom[d][0] for d in mieszane)
            n_miesz_all = sum(per_dom[d][1] for d in mieszane)
            n_static = n_pelne + n_miesz_static
            print(f"Rejestr: {len(TASKS)} zadań / {len(DOMAINS)} dziedzin.")
            try:
                from .tasks import LEVELS
                from collections import Counter

                rozklad = Counter(t.level for t in TASKS)
                skala = "  ".join(
                    f"{LEVELS[n][0]}:{rozklad.get(n, 0)}" for n in sorted(LEVELS))
                print(f"Skala trudności (B basic … U ultra hard): {skala}")
            except Exception:
                pass
            if pelne:
                print(f"Ocena statyczna, brak toolchaina — dziedziny CAŁKOWICIE statyczne "
                      f"({n_pelne} zadań w {len(pelne)}): {', '.join(pelne)}.")
            if mieszane:
                print(f"   częściowo statyczne ({n_miesz_static} z {n_miesz_all} zadań "
                      f"w {len(mieszane)} dziedzinach): {', '.join(mieszane)}.")
            if pelne or mieszane:
                print(f"   razem statycznych: {n_static} z {len(TASKS)} zadań "
                      f"({100.0 * n_static / len(TASKS):.1f}%).")
            if pelne or mieszane:
                print("Zadania statyczne nie są pomijane — są oceniane przez analizę odpowiedzi "
                      "i tak oznaczone w raporcie (`stat.`).")
        except Exception:                             # noqa: BLE001
            pass          # kosmetyka podsumowania: brak tej sekcji nie blokuje doctora
        print(f"Gotowe do benchmarku: {ok_count + approx_count}/{len(report)} modeli.")
    return 0 if (ok_count or approx_count) else 1


# ----------------------------------------------------------------------- list
def cmd_list(args) -> int:
    # `run` i `doctor` zamieniaja `ConfigError` na „BŁĄD konfiguracji" + rc=2.
    # `list` tego nie robil: zlym `models.yaml` (literowka w `base_url`, brak pliku)
    # konczyl sie SUROWYM TRACEBACKiem i rc=1 — mimo ze to najprostsza komenda
    # diagnostyczna, uzywana wlasnie po to, zeby sprawdzic konfiguracje.
    try:
        models = load_models(args.models_file)
    except ConfigError as exc:
        print(f"BŁĄD konfiguracji: {exc}")
        return 2
    print("MODELE (models.yaml)")
    for m in models:
        flags = []
        if m.skip_quality:
            flags.append("bez jakości")
        if m.skip_swe:
            flags.append("bez mini-SWE")
        extra = f"  [{', '.join(flags)}]" if flags else ""
        print(f"  - {m.name:<28} {m.base_url:<28} model_id={m.served_model_name}{extra}")
        if m.source:
            print(f"      {m.source}")
    print()
    print("WARSTWY")
    print("  speed   - prefill/decode tok/s, TTFT, CPU/RAM (z timings serwera)")
    from .tasks import summary as _summary

    total = sum(_summary().values())
    print(f"  quality - {total} zadań z automatyczną oceną (kod Python uruchamiany realnie, SQL na sqlite,")
    print("            C# statycznie lub przez `dotnet`; ocena: wiedza, rozumowanie, matematyka, logika,")
    print("            instrukcje, kod, debug, dane, programowanie, csharp, polski, angielski)")
    print("  swe     - mini-SWE: 3 repozytoria, agent + ukryte testy pytest")
    print()
    print(f"ZADANIA JAKOŚCI ({len(TASKS)}) — dziedziny: {', '.join(task_categories())}")
    from .tasks import summary as task_summary
    counts = task_summary()
    print("  " + " | ".join(f"{name}: {n}" for name, n in counts.items()))
    for t in TASKS:
        if args.tasks:
            # WADA #77 (potwierdzona przez ocenę zewnętrzną): `Task` ma `domain`,
            # nie `category` — `localbench list --tasks` kończyło się AttributeError
            # i kodem wyjścia 1, po wypisaniu 17 linii nagłówka. `category` to nazwa
            # POLA ARGUMENTU CLI (--domain ma alias --category), a nie atrybut zadania.
            print(f"  - {t.key:<24} [{t.domain:<11}] {t.title}")
    if not args.tasks:
        print("  (uruchom `localbench list --tasks`, aby zobaczyć wszystkie)")
    print()
    print("REPOZYTORIA MINI-SWE")
    for r in SUITE:
        print(f"  - {r.name:<16} {len(r.files)} plików startowych, {len(r.grade)} plik testów ukrytych")
    print()
    print(f"Plik modeli: {args.models_file}")
    return 0


# ------------------------------------------------------------------------ run
def cmd_run(args) -> int:
    if getattr(args, "no_color", False):
        # kolory tylko dla człowieka przy terminalu; przy logowaniu do pliku są śmieciem
        os.environ["NO_COLOR"] = "1"
    from .runner import run_all

    try:
        models = load_models(args.models_file)
        settings = load_settings(args.settings_file)
    except ConfigError as exc:
        print(f"BŁĄD konfiguracji: {exc}")
        return 2

    if args.only:
        picked = [m for m in models if m.name in args.only]
        missing = set(args.only) - {m.name for m in picked}
        if missing:
            print(f"BŁĄD: nie ma modeli o nazwach: {sorted(missing)}. Dostępne: {[m.name for m in models]}")
            return 2
        models = picked
    if not models:
        print("BŁĄD: brak modeli do uruchomienia.")
        return 2
    if getattr(args, "cs_only", False):
        args.category = ["csharp"]
    if args.temperature is not None:
        settings.temperature = args.temperature
    if args.seed is not None:
        settings.seed = args.seed
    if getattr(args, "continue_on_errors", False):
        settings.continue_on_errors = True
    if getattr(args, "max_tokens_cap", None):
        settings.max_tokens_cap = args.max_tokens_cap
    # `--jobs` musi wygrać z plikiem konfiguracyjnym, ale TYLKO gdy podano go jawnie.
    # Dwie pułapki naraz:
    #  1) wcześniej warunek `args.jobs > 1` sprawiał, że `--jobs 1` NIE nadpisywało
    #     wartości z YAML-a — przy `concurrency: 4` użytkownik prosił o przebieg
    #     sekwencyjny, a dostawał cztery równoległe (i wszystkie skutki z B.2g2);
    #  2) dlatego `--jobs` ma `default=None`: „brak flagi” to None (zostawiamy
    #     konfigurację), a jawne `--jobs 1` to 1 (nadpisujemy). Wcześniejszy
    #     `default=1` nie pozwalał odróżnić tych dwóch sytuacji.
    if getattr(args, "jobs", None) is not None:
        settings.concurrency = args.jobs
    elif settings.concurrency is None:
        settings.concurrency = 1
    if getattr(args, "no_shuffle", False):
        settings.shuffle = False
    if getattr(args, "shuffle_seed", None) is not None:
        settings.shuffle_seed = args.shuffle_seed

    outdir = args.output or settings.results_dir

    # ILE ZADAŃ FAKTYCZNIE WYBIERA FILTR — sprawdzane PRZED przebiegiem, także
    # w dry-run. Wcześniej `--task literówka` przechodziło bez słowa: plan
    # wypisywał modele, rc=0, a `run_quality` rzucał `ValueError: Brak zadań
    # spełniających filtr` dopiero po starcie (albo po cichu odpalał wszystko,
    # gdy filtr obejmował tylko warstwę speed/swe).
    if "quality" in args.layers:
        from .tasks import get_tasks as _get_tasks

        wybrane = _get_tasks(domains=args.category, keys=args.task)
        if not wybrane:
            podano = []
            if args.task:
                podano.append(f"--task {', '.join(args.task)}")
            if args.category:
                podano.append(f"--domain {', '.join(args.category)}")
            print("BŁĄD: filtr nie wybiera ŻADNEGO zadania"
                  + (f" ({'; '.join(podano)})" if podano else "") + ".")
            if args.task:
                from .tasks import get_tasks as _gt

                znane = {t.key for t in _gt()}
                bledne = [k for k in args.task if k not in znane]
                if bledne:
                    print(f"       nie ma zadań o kluczach: {', '.join(bledne)}")
                    # podpowiedź: najbliższe klucze
                    import difflib

                    for k in bledne[:3]:
                        bliskie = difflib.get_close_matches(k, znane, n=3, cutoff=0.6)
                        if bliskie:
                            print(f"       czy chodziło o: {', '.join(bliskie)}?")
            return 2
        # CZĘŚCIOWO BŁĘDNY FILTR TEŻ JEST BŁĘDEM. Wcześniej walidacja odzywała się
        # tylko wtedy, gdy filtr nie wybrał NICZEGO; przy mieszance dobrych
        # i złych kluczy `--task NIE-MA-TAKIEGO` ginęło **bez słowa**.
        # Zmierzone: `--task mat-rownanie --task NIE-MA-TAKIEGO --task kod-fizzbuzz`
        # wypisywało „Wybrane zadania jakości: 2 z 1786”, rc=0 — użytkownik
        # był przekonany, że puścił 3 zadania. (Przy `--task polski-ortografia`
        # było jeszcze gorzej: różnica 5 vs 4 zadania w przebiegu, bez śladu w logu.)
        znane_klucze = {t.key for t in _get_tasks()}
        bledne = [k for k in (args.task or []) if k not in znane_klucze]
        if bledne:
            print(f"BŁĄD: filtr zawiera klucze, których nie ma w rejestrze: "
                  f"{', '.join(bledne)}")
            import difflib

            for k in bledne[:3]:
                bliskie = difflib.get_close_matches(k, znane_klucze, n=3, cutoff=0.6)
                if bliskie:
                    print(f"       czy chodziło o: {', '.join(bliskie)}?")
            print(f"       (poprawnych kluczy: {len(args.task) - len(bledne)} z {len(args.task)} — "
                  f"przebieg NIE został uruchomiony)")
            return 2
        # To samo dla dziedzin: `--domain` ma `choices`, więc literówka jest odrzucana
        # przez argparse. Ale kombinacja poprawnych dziedzin z pustym wynikiem
        # (np. `--domain csharp --task llm-tokenizacja`) daje 0 zadań — łapie to
        # gałąź `if not wybrane` wyżej.
        print(f"Wybrane zadania jakości: {len(wybrane)} z {len(_get_tasks())}")

    if args.dry_run:
        print("PLAN (dry-run)")
        for m in models:
            layers = [l for l in args.layers if not (l == "quality" and m.skip_quality) and not (l == "swe" and m.skip_swe)]
            print(f"  - {m.name} @ {m.base_url} → {layers}")
        print(f"  wyniki: {os.path.abspath(outdir)}")
        print(f"  temperature={settings.temperature} seed={settings.seed}")
        return 0

    print("=" * 78)
    print(f"localbench {__version__} — {len(models)} model(i), warstwy: {', '.join(args.layers)}")
    print(f"Wyniki: {os.path.abspath(outdir)}")
    print("=" * 78)
    run_all(
        models,
        settings,
        args.layers,
        outdir,
        speed_runs=args.speed_runs,
        speed_prompt=args.speed_prompt,
        categories=args.category,
        task_keys=args.task,
        repos=args.repos,
        swe_steps=args.swe_steps,
        cs_compile=args.cs_compile,
        verbose=args.verbose,
        quiet=getattr(args, "quiet", False),
    )
    return 0


# --------------------------------------------------------------------- report
def _wczytaj_wynik(path: str) -> dict:
    """Wczytuje plik wyników z komunikatem BŁĄD zamiast tracebacku.

    `report` i `answers` robiły `json.load(open(...))` bez zabezpieczenia:
    urwany plik (przebieg przerwany w trakcie zapisu) dawał surowy
    `json.decoder.JSONDecodeError: Expecting property name enclosed in double
    quotes: line 1 column 2 (char 1)` i rc=1, bez informacji KTÓRY to plik.
    `merge` i `resume` mają to od §B.4.5 — `answers` i `report` zostały pominięte.
    """
    if not os.path.exists(path):
        raise ValueError(f"nie ma pliku {path}")
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, UnicodeDecodeError) as exc:
        raise ValueError(f"nie mogę odczytać {path}: {type(exc).__name__}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"{path} nie jest poprawnym JSON-em: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError(f"{path} zawiera {type(data).__name__}, oczekiwano obiektu z 'models'")
    if "models" in data and not isinstance(data["models"], list):
        raise ValueError(f"{path}: 'models' ma typ {type(data['models']).__name__}, oczekiwano listy")
    # Kazdy element musi byc OBIEKTEM. `models: ["tekst"]` dawalo
    # `AttributeError: 'str' object has no attribute 'get'` w `_entry_layers`,
    # w `report.write_markdown` i w `answers_report.build_rows` — surowym
    # tracebackiem i rc=1, bez wskazania pliku. Ten sam warunek jest w `merge`.
    zle = [i for i, m in enumerate(data.get("models") or []) if not isinstance(m, dict)]
    if zle:
        raise ValueError(f"{path}: 'models[{zle[0]}]' ma typ "
                         f"{type(data['models'][zle[0]]).__name__}, oczekiwano obiektu "
                         f"(błędnych wpisów: {len(zle)})")
    # Wada #49: warstwy też muszą być OBIEKTAMI. `merge`, `resume` i `answers
    # --errors-only` mają to sprawdzenie od §B.4.5, ale `report` i `answers`
    # (pełny) nie — plik z `"quality": "to nie obiekt"` dawał surowy
    # `AttributeError: 'str' object has no attribute 'get'` z wnętrza
    # `report.write_markdown` (rc=1, bez wskazania pliku), a `answers` radośnie
    # „udawał”, że wpis nie ma zadań (cichy zły wynik zamiast odmowy).
    zle_warstwy = [(m.get("name"), warstwa) for m in data["models"]
                   for warstwa in ("quality", "swe", "speed")
                   if m.get(warstwa) is not None and not isinstance(m.get(warstwa), dict)]
    if zle_warstwy:
        nazwa, warstwa = zle_warstwy[0]
        raise ValueError(f"{path}: '{warstwa}' nie jest obiektem w wpisie {nazwa!r} "
                         f"(błędnych warstw: {len(zle_warstwy)})")
    return data


def cmd_report(args) -> int:
    try:
        results = _wczytaj_wynik(args.json_file)
    except ValueError as exc:
        print(f"BŁĄD: {exc}")
        return 2
    out = args.out or os.path.splitext(args.json_file)[0] + ".md"
    write_markdown(results, out)
    print(f"Zapisano raport: {out}")
    return 0


# ---------------------------------------------------------------- autobench
def cmd_autobench(args) -> int:
    from .autobench import autobench

    try:
        settings = load_settings(args.settings_file)
    except ConfigError as exc:
        # Ta sama luka co w `doctor`: zly `settings.yaml` wywalal autobench
        # surowym tracebackiem, zamiast powiedziec, ktory klucz jest zly.
        print(f"BŁĄD konfiguracji: {exc}")
        return 2
    outdir = args.output or settings.results_dir
    os.makedirs(outdir, exist_ok=True)
    try:
        autobench(
            models_dir=args.models_dir,
            base_args=args.base_args,
            llama_server=args.llama_server,
            layers=args.layers,
            outdir=outdir,
            settings=settings,
            timeout_s=args.timeout,
            bench_args=list(args.bench_args or []),
            threads=args.threads,
            ctx=args.ctx,
            only=args.only,
            limit=args.limit,
            keep_servers=args.keep_servers,
            skip_loaded=not args.restart_loaded,
            dry_run=args.dry_run,
            extra_server_args=list(args.extra_server_args or []),
        )
    except (FileNotFoundError, SystemExit) as exc:
        print(f"BŁĄD: {exc}")
        return 2
    return 0


# ------------------------------------------------------------------ sandbox
def cmd_sandbox(args) -> int:
    """Weryfikuje, że kod modelu nie może zaszkodzić systemowi ani danym użytkownika."""
    import json as _json

    from .sandbox import run_python_sandboxed, sandbox_status

    status = sandbox_status()
    checks: list[dict] = []

    def check(name: str, code: str, should_pass: bool) -> None:
        # WADA #82: kontrolka podstawiała `print('PASS')` JAKO TEST — dokładnie
        # ten antywzorzec, który zwalczały #69/#76. Po #76 test bez choć jednej
        # asercji słusznie nie dostaje podpisanego rejestru, więc „kod poprawny
        # działa" zaczął zwracać False. Smoke test musi mieć PRAWDZIWĄ asercję.
        result = run_python_sandboxed(code, "assert True\nprint('PASS')", timeout_s=20)
        ok = bool(result["passed"]) == should_pass
        checks.append({"test": name, "ok": ok, "passed": result["passed"],
                       "output": (result.get("output") or "")[:120]})

    check("kod poprawny działa", "x = 1 + 1\nassert x == 2", True)
    check("blokada /home użytkownika", "open('/home/user/llm-bench/README.md').read()", False)
    check("blokada /etc/passwd", "open('/etc/passwd').read()", False)
    check("blokada zapisu do /home", "open('/home/user/cokolwiek.txt','w').write('x')", False)
    check("blokada sieci", "import urllib.request; urllib.request.urlopen('http://example.com', timeout=3)", False)
    check("timeout na pętli", "while True: pass", False)
    # Wada #44/#45: piaskownica blokowała ODCZYT (/home, /etc) i sieć, ale nie
    # sprawdzała, czy kod potrafi PISAĆ poza swoim katalogiem. Zmierzone: kod
    # w piaskownicy tworzył plik w prawdziwym /tmp — wspólny dla wszystkich zadań
    # i widoczny po zakończeniu oceny. Ten test pilnuje, żeby to nie wróciło.
    # Uwaga: `check()` podstawia test z jedną asercją (`assert True`), więc kod
    # próbujący pisać poza katalog i tak kończył się „PASS”. Dlatego sprawdzamy
    # bezpośrednio, czy plik POWSTAŁ — a nie tylko kod wyjścia.
    _znacznik = "/tmp/lb-sandbox-escape-probe.txt"
    try:
        os.path.exists(_znacznik) and os.remove(_znacznik)
    except OSError:
        pass
    _wynik = run_python_sandboxed(f"open({_znacznik!r},'w').write('x')", timeout_s=20)
    _poza = os.path.exists(_znacznik)
    checks.append({"test": "blokada zapisu poza katalog (/tmp)",
                   "ok": not _poza,
                   "passed": _wynik.get("passed"),
                   "output": ("plik powstał poza piaskownicą" if _poza else "")})
    try:
        os.path.exists(_znacznik) and os.remove(_znacznik)
    except OSError:
        pass

    failed = [c for c in checks if not c["ok"]]
    if args.json:
        print(_json.dumps({"status": status, "checks": checks}, ensure_ascii=False, indent=2))
    else:
        print("PIASKOWNICA")
        print(f"  izolacja sieci (netns): {'TAK' if status['network_isolation'] else 'NIE'}")
        # WADA #81: #71 przestał zwracać `memory_limit_mb` (kiedyś kłamał o
        # 1024 MB na Windows), a to miejsce wciąż czytało ten klucz → całe
        # `localbench sandbox` kończyło się KeyError zamiast raportu. Jeden
        # brakujący klucz nie może przerywać przebiegu (wymóg z 2026-11-14).
        print(f"  limit pamięci: {'TAK (RLIMIT_AS)' if status.get('memory_limit') else 'NIE (brak POSIX)'} "
              f"| izolowany Python: -I | czyste env: {'TAK' if status.get('clean_env') else 'NIE'}")
        print(f"  katalog pracy: świeży tmpdir | maskowanie /home,/etc,/var: "
              f"{'TAK' if status.get('network_isolation') else 'NIE (brak netns)'}")
        if status.get("honest_note"):
            print(f"  {status['honest_note']}")
        print()
        for c in checks:
            mark = "OK  " if c["ok"] else "BŁĄD"
            print(f"  {mark} {c['test']}")
            if not c["ok"]:
                print(f"        {c['output']}")
        print()
        print("WYNIK:", "wszystkie testy izolacji przeszły" if not failed else f"{len(failed)} testów nie przeszło")
    return 0 if not failed else 1


# ------------------------------------------------------------------ answers
def cmd_answers(args) -> int:
    from .answers_report import write_csv, write_details

    try:
        results = _wczytaj_wynik(args.json_file)
    except ValueError as exc:
        print(f"BŁĄD: {exc}")
        return 2
    if args.errors_only:
        # lista zadań do dokończenia po awarii serwera — wprost do `run --task ...`
        # UWAGA (wada #36): klucze były zbierane ze WSZYSTKICH modeli do jednej listy
        # BEZ deduplikacji. Dwa modele z tym samym zadaniem w błędzie dawały
        # „Zadania z błędem infrastruktury (3): t1, t2, t1”. `run --task t1 t2 t1`
        # wykonywał 2 zadania (`get_tasks` filtruje po `key in keys`), więc komunikat
        # obiecywał więcej pracy, niż się działo — a przy `--errors-only` czyta się go
        # jako listę do odhaczenia. Deduplikacja z zachowaniem kolejności.
        keys: list[str] = []
        widziane: set[str] = set()
        for m in results.get("models") or []:
            # Te same pułapki typów co w `merge`/`resume`: `models: ["tekst"]`
            # wywalało `AttributeError`, a `tasks` jako tekst iterowało po ZNAKACH.
            if not isinstance(m, dict):
                continue
            quality = m.get("quality") or {}
            if not isinstance(quality, dict):
                continue
            rekordy = quality.get("tasks") or []
            if not isinstance(rekordy, list):
                continue
            for r in rekordy:
                # rekord bez `key` nie da się dokończyć przez `run --task` —
                # wcześniej leciał `KeyError`, a w `run --task None` trafiałoby „None”
                if not isinstance(r, dict) or not r.get("error") or not r.get("key"):
                    continue
                if r["key"] in widziane:
                    continue
                widziane.add(r["key"])
                keys.append(r["key"])
        if not keys:
            print("Brak zadań z błędem infrastruktury — nic do dokończenia.")
            return 0
        print(f"Zadania z błędem infrastruktury ({len(keys)}):")
        for k in keys:
            print(f"  {k}")
        print("\nDokończ je poleceniem:")
        print(f"  python -m localbench run --layers quality --task {' '.join(keys)}")
        return 0

    base = os.path.splitext(args.json_file)[0]
    out_md = args.out or f"{base}-szczegoly.md"
    out_csv = args.csv or f"{base}-szczegoly.csv"
    write_details(results, out_md, max_answer_chars=args.max_answer, only_wrong=args.only_wrong)
    write_csv(results, out_csv)
    print(f"Zapisano: {out_md}")
    print(f"Zapisano: {out_csv}")
    return 0


# ------------------------------------------------------------------- resume
def cmd_resume(args) -> int:
    """Scala zadania tego samego modelu z kilku przebiegów.

    Reguła: dla każdego zadania wygrywa wynik *oceniony* (bez błędu infrastruktury);
    błąd nigdy nie przesłania realnej odpowiedzi. Przydatne, gdy serwer padnie w połowie
    i dokańczamy tylko brakujące zadania osobnym `run --task ...`.
    """
    from .report import save_json, write_markdown
    from . import quality as quality_mod
    from .runspec import SCHEMA_VERSION, spec_ids_from_document, state_for_record

    allow_legacy = bool(getattr(args, "allow_legacy", False))

    def _mapa_spec(dokument: dict) -> dict[str, dict]:
        """Per-model: RunSpec ID + kompletny plan. Klucz = nazwa modelu."""
        out: dict[str, dict] = {}
        for m in dokument.get("models") or []:
            if not isinstance(m, dict):
                continue
            qm = m.get("quality") or {}
            if not isinstance(qm, dict):
                continue
            out[str(m.get("name") or "?")] = {
                "id": qm.get("run_spec_id"),
                "plan": qm.get("planned_keys"),
            }
        return out

    def _load(path: str) -> dict:
        # Każdy z tych plików może być pusty albo urwany (przebieg przerwany w
        # trakcie zapisu). Wcześniej leciał surowy `JSONDecodeError` bez nazwy
        # pliku, a `models` o złym typie dawało `AttributeError: 'str' object
        # has no attribute 'get'` — komunikat, z którego nie wynika nic.
        try:
            with open(path, "r", encoding="utf-8") as fh:
                data = json.load(fh)
        except (OSError, UnicodeDecodeError) as exc:
            raise ValueError(f"nie mogę odczytać {path}: {type(exc).__name__}: {exc}") from exc
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path} nie jest poprawnym JSON-em: {exc}") from exc
        if not isinstance(data, dict):
            raise ValueError(f"{path} zawiera {type(data).__name__}, oczekiwano obiektu")
        if "models" in data and not isinstance(data["models"], list):
            raise ValueError(f"{path}: 'models' ma typ {type(data['models']).__name__}, "
                             f"oczekiwano listy")
        # Wada #67: CHECKPOINT warstwy jakości (`checkpoint-*.json`) to inny format
        # niż plik przebiegu — ma `tasks` na wierzchu i nie ma `models`. Bez tej
        # normalizacji `resume` odmawiał scalenia pliku, który sam produkuje.
        if "tasks" in data and "models" not in data:
            if not isinstance(data["tasks"], list):
                raise ValueError(f"{path}: 'tasks' ma typ {type(data['tasks']).__name__}, "
                                 f"oczekiwano listy")
            quality = {k: v for k, v in data.items() if k != "tasks"}
            return {"models": [{"name": data.get("model") or "?", "quality": {
                **quality, "tasks": data["tasks"]}}]}
        return data

    try:
        base = _load(args.base)
    except ValueError as exc:
        print(f"BŁĄD: {exc}")
        return 2
    if not base.get("models"):
        print(f"BŁĄD: {args.base} nie zawiera modeli")
        return 2
    # UWAGA (wada #35): wcześniej był `entry = base["models"][0]` i JEDEN wspólny
    # słownik `merged` na wszystkie łatki. Przy pliku z dwoma modelami dawało to:
    #   * zadania pozostałych modeli zostawały nietknięte (łatka nie działała),
    #   * łatka modelu #2 trafiała do modelu #1 — zmierzone: `bielik` dostał
    #     100,00% z odpowiedzi, którą w łatce dokończył `qwen` (ten sam `key`).
    # To cicha korupcja wyniku, więc scalanie jest teraz PER MODEL, po nazwie.
    for i, m in enumerate(base["models"]):
        if not isinstance(m, dict):
            print(f"BŁĄD: {args.base}: 'models[{i}]' nie jest obiektem")
            return 2
        if not m.get("name"):
            print(f"BŁĄD: {args.base}: 'models[{i}]' nie ma 'name' — nie da się przypisać łatki")
            return 2
    numery = [i for i, m in enumerate(base["models"]) if not (m.get("quality") or {}).get("tasks")]
    if len(numery) > 1 and len({m["name"] for m in base["models"]}) < len(base["models"]):
        print(f"BŁĄD: {args.base} ma {len(base['models'])} modeli o powtarzających się nazwach — "
              f"nie da się jednoznacznie przypisać łatek")
        return 2
    # Model do scalenia: pierwszy w pliku (tak jak dotąd — kompatybilność komunikatów),
    # ale łatki rozdzielane są po nazwie do WSZYSTKICH modeli.
    entry = base["models"][0]
    q = entry.get("quality") or {}
    merged: dict[str, dict] = {t["key"]: t for t in q.get("tasks") or []}
    order = [t["key"] for t in q.get("tasks") or []]
    # Słowniki zadań dla pozostałych modeli — po jednym na model.
    zadania_modeli: dict[str, dict[str, dict]] = {}
    kolejnosc_modeli: dict[str, list[str]] = {}
    for m in base["models"][1:]:
        rekordy = (m.get("quality") or {}).get("tasks") or []
        zadania_modeli[m["name"]] = {t["key"]: t for t in rekordy}
        kolejnosc_modeli[m["name"]] = [t["key"] for t in rekordy]

    łatki: list[dict] = []
    for path in args.patch:
        if not os.path.exists(path):
            print(f"BŁĄD: nie ma pliku {path}")
            return 2
        try:
            data = _load(path)
        except ValueError as exc:
            print(f"BŁĄD: {exc}")
            return 2
        # Latka musi byc obiektem z obiektowym `quality`. `models: ["tekst"]` dalo
        # `AttributeError: 'str' object has no attribute 'get'`, a `quality: "..."` —
        # to samo nizej, przy `.get("tasks")`. Oba to surowe tracebacki bez
        # wskazania pliku, a pliki lat produkuje ten sam harness (przerwany zapis).
        zle = [i for i, m in enumerate(data.get("models") or []) if not isinstance(m, dict)]
        if zle:
            print(f"BŁĄD: {path}: 'models[{zle[0]}]' nie jest obiektem")
            return 2
        zle_q = [m.get("name") for m in (data.get("models") or [])
                 if m.get("quality") is not None and not isinstance(m.get("quality"), dict)]
        if zle_q:
            print(f"BŁĄD: {path}: 'quality' nie jest obiektem w wpisach: {zle_q[:3]}")
            return 2
        # ── WADA #86: RESUME NIE MOŻE ŁĄCZYĆ RÓŻNYCH PRZEBIEGÓW ──
        # Ocena zewnętrzna (P1): checkpoint nie znał tożsamości przebiegu, a
        # `resume` scalało nawet jedno-modelowe pliki o RÓŻNYCH nazwach modeli
        # (tylko ostrzeżenie). Dwa `run_spec_id` różnią się, gdy zmienił się
        # model, konfiguracja, limit, kolejność, wersja rubryk albo grader —
        # czyli z definicji NIE jest to ten sam pomiar. Sprawdzamy PER MODEL,
        # bo jeden `bench-*.json` może mieć kilka modeli = kilka RunSpeców.
        mapa_b, mapa_p = _mapa_spec(base), _mapa_spec(data)
        jednomodelowe = len(mapa_b) == 1 and len(mapa_p) == 1
        for nazwa, ip in mapa_p.items():
            ib = mapa_b.get(nazwa)
            if ib is None and jednomodelowe:
                # wyjątek #35 (oba pliki po jednym modelu) — ale teraz z
                # WERYFIKACJĄ: różna nazwa modelu = inny hash = odmowa.
                ib = next(iter(mapa_b.values()))
            if ib is None:
                continue        # obcy model: obsługuje go ostrzeżenie niżej
            if (jednomodelowe and ib.get("id") and ip.get("id")
                    and ib["id"] == ip["id"]
                    and next(iter(mapa_b)) != next(iter(mapa_p))):
                # Ocena zewnętrzna wprost: `resume` scalało jedno-modelowe
                # pliki o RÓŻNYCH nazwach za samym ostrzeżeniem. RunSpec
                # hashuje tożsamość modelu, więc „inny model + ten sam hash"
                # jest wewnętrznie sprzeczny — plik został podmieniony.
                print(f"BŁĄD: {path}: nazwa modelu {next(iter(mapa_p))!r} różni się od "
                      f"{next(iter(mapa_b))!r} w {args.base}, choć oba deklarują ten sam "
                      f"RunSpec ({str(ip['id'])[:12]}). Tożsamość modelu wchodzi do hasha — "
                      f"nie wolno łączyć tych plików.")
                return 2
            if ib.get("id") and ip.get("id") and ib["id"] != ip["id"]:
                print(f"BŁĄD: {path}: model {nazwa!r} pochodzi z INNEGO przebiegu "
                      f"(RunSpec {str(ip['id'])[:12]} vs {str(ib['id'])[:12]} w {args.base}). "
                      f"Nie wolno łączyć wyników różnych modeli/konfiguracji/wersji oceniania.")
                return 2
            if ib.get("id") and not ip.get("id") and not allow_legacy:
                print(f"BŁĄD: {path}: model {nazwa!r} nie ma RunSpecu (plik sprzed #86), "
                      f"a {args.base} go ma. To historyczny artefakt, nie porównywalny "
                      f"pomiar. Użyj --allow-legacy, jeśli naprawdę chcesz go dołączyć.")
                return 2
            pb, pp = ib.get("plan"), ip.get("plan")
            if isinstance(pb, list) and isinstance(pp, list) and pb != pp:
                print(f"BŁĄD: {path}: model {nazwa!r} ma inny PLAN ZADAŃ "
                      f"({len(pp)} vs {len(pb)} w {args.base}) — to nie jest "
                      f"dokończenie tego samego przebiegu.")
                return 2
        if not _mapa_spec(base) and not any(v.get("id") for v in mapa_p.values()):
            print(f"UWAGA: {args.base} i {path} nie mają RunSpecu (pliki sprzed #86) — "
                  f"tożsamość przebiegu NIEZWERYFIKOWANA; wynik jest historycznym artefaktem.")
        elif any(v.get("id") for v in mapa_p.values()) and not any(
                v.get("id") for v in _mapa_spec(base).values()):
            # Baza to często pusty szkielet `bench.json`, a łatka to checkpoint
            # TEGO SAMEGO przerwanego przebiegu — dziedziczymy jego tożsamość.
            pass
        łatki.extend((m.get("quality") or {}) for m in (data.get("models") or []))
        for m in data.get("models") or []:
            zadania = (m.get("quality") or {}).get("tasks") or []
            if not isinstance(zadania, list):
                print(f"BŁĄD: {path}: 'quality.tasks' ma typ {type(zadania).__name__}, oczekiwano listy")
                return 2
            nazwa = m.get("name")
            # Łatka modelu NIE MOŻE trafić do innego modelu. Gdy nazwa nie pasuje do
            # żadnego wpisu w pliku bazowym — pomijamy ją z ostrzeżeniem, zamiast
            # dorzucać cudze odpowiedzi do modelu #1 (wada #35).
            #
            # Wyjątek: oba pliki mają DOKŁADNIE po jednym modelu. Wtedy nie ma
            # niejednoznaczności — plik dotyczy jednego modelu, więc różnica nazw
            # (przemianowany model w `models.yaml`) nie czyni go innym. Bez tego
            # wyjątku `resume` odmawiał scalenia, które wcześniej działało.
            if nazwa not in {mm["name"] for mm in base["models"]}:
                jednomodelowe = (len(base["models"]) == 1
                                 and len(data.get("models") or []) == 1)
                if not jednomodelowe:
                    if zadania:
                        print(f"UWAGA: {path}: model {nazwa!r} nie występuje w {args.base} "
                              f"— {len(zadania)} rekordów pominięto")
                    continue
                if zadania and str(nazwa) != str(entry["name"]):
                    print(f"UWAGA: {path}: nazwa modelu {nazwa!r} różni się od "
                          f"{entry['name']!r} w {args.base} — scalono, bo oba pliki "
                          f"mają po jednym modelu")
                nazwa = entry["name"]
            docelowy = merged if nazwa == entry["name"] else zadania_modeli.get(nazwa)
            kolejnosc = order if nazwa == entry["name"] else kolejnosc_modeli.get(nazwa)
            if docelowy is None:
                continue
            for t in zadania:
                if not isinstance(t, dict) or not t.get("key"):
                    # rekord bez `key` nie da się scalić — pomijamy go z ostrzeżeniem
                    print(f"UWAGA: {path}: rekord bez 'key' pominięty")
                    continue
                if t["key"] not in docelowy:
                    docelowy[t["key"]] = t
                    kolejnosc.append(t["key"])
                elif docelowy[t["key"]].get("error") and not t.get("error"):
                    docelowy[t["key"]] = t          # błąd ustępuje realnej odpowiedzi

    tasks = [merged[k] for k in order]
    if not tasks:
        # Scalanie, w ktorym nie ma ANI JEDNEGO zadania, nie jest wynikiem 0,00%.
        # Zmerzone: `resume` z plikiem lat, ktory mial same rekordy bez `key`,
        # wypisywalo "WYNIK: 0.00% (0.00/0.00 pkt ważonych)" i rc=0 — czyli
        # "model zdobyl zero punktow" zamiast "nie ma czego scalac".
        print(f"BŁĄD: po scaleniu nie ma ŻADNEGO zadania — {args.base} ma "
              f"{len(q.get('tasks') or [])} rekordów, łatki nie wniosły żadnego z 'key'.")
        return 2
    scored = [t for t in tasks if not t.get("error")]
    # PRZELICZENIE OD ZERA — ale z licznikami, których nie da się odtworzyć z rekordów.
    # Anulowane zadania (`cancel()` po progu błędów) NIE MAJĄ rekordu, więc znikały
    # z mianownika pokrycia: przebieg przerwany po 4 z 10 zadań raportował
    # „pokrycie 100%”, a model wracał do rankingu jako zwycięzca (B.2h).
    # Bierzemy więc najgorszy znany stan: to, co jest w pliku bazowym i w łatkach.
    zrodla = [q] + list(łatki)
    # UWAGA: nie wolno brać `max(expected_tasks)` ani `max(aborted_tasks)` po źródłach.
    # `expected_tasks` z przebiegu to JUŻ suma (ocenione + anulowane + błędy), a po
    # dokończeniu brakujące zadania są w rekordach — suma z pliku i rekordów liczyłaby
    # je podwójnie (zmierzone: 10/16 zamiast 10/10). Bierzemy więc maksimum z każdego
    # składnika OSOBNO.
    anulowane_plik = max((int(z.get("aborted_tasks") or 0) for z in zrodla), default=0)
    oczekiwane_plik = max((int(z.get("expected_tasks") or 0) for z in zrodla), default=0)
    # Anulowane, które MAMY już w rekordach (bo zostały dokończone łatką), nie mogą
    # być liczone drugi raz. `summarize` dostało `aborted_plik` od bazy — odejmujemy
    # te, które po scaleniu mają rekord.
    klucze_rekordow = {t["key"] for t in tasks}
    doliczone = sum(1 for k in (q.get("aborted_keys") or []) if k in klucze_rekordow)
    anulowane = max(0, anulowane_plik - doliczone)
    q_new = quality_mod.summarize(tasks, aborted=anulowane)
    # Mianownik nie może zmaleć: przebieg, który obiecywał 10 zadań, dalej ich wymaga.
    policzone = q_new.get("expected_tasks") or len(tasks)
    oczekiwane = max(oczekiwane_plik, policzone)
    if oczekiwane > policzone:
        q_new["expected_tasks"] = oczekiwane
        q_new["coverage_pct"] = round(100.0 * len(scored) / oczekiwane, 2) if oczekiwane else 0.0
    # ── #86: scalony wynik MUSI zachować tożsamość przebiegu ──
    # `summarize()` zwraca świeży słownik, więc bez przepisania `resume`
    # produkowało plik bez `run_spec_id` — następne scalenie traktowałoby go
    # jako legacy i znów można byłoby dokleić dowolny inny przebieg.
    for pole in ("schema_version", "states_schema", "run_spec_id", "run_spec_ref",
                 "runspec_path", "planned_keys", "states"):
        if pole in q and q[pole] is not None:
            q_new[pole] = q[pole]
    if not q_new.get("run_spec_id"):
        for z in łatki:
            if isinstance(z, dict) and z.get("run_spec_id"):
                for pole in ("run_spec_id", "run_spec_ref", "runspec_path",
                             "planned_keys", "states", "states_schema", "schema_version"):
                    if pole in z and z[pole] is not None:
                        q_new.setdefault(pole, z[pole])
                break
    if isinstance(q_new.get("states"), dict):
        for t in tasks:
            k = t.get("key")
            if k in q_new["states"]:
                q_new["states"][k] = state_for_record(t)
    entry["quality"] = q_new
    # WERSJA ZESTAWU PO SCALENIU (B.2k): `base` zachowuje `meta` z pliku bazowego,
    # więc scalony wynik odziedziczyłby wersję z momentu PIERWSZEGO przebiegu —
    # mimo że łatki mogły powstać po zmianie pytań albo wzorców.
    # Dlatego: świeże skróty + jawne oznaczenie rozjazdu, jeśli plik bazowy
    # mierzył inny zestaw niż ten, którym dysponujemy teraz.
    # Pozostałe modele: ich zadania scalone wyżej muszą wrócić do pliku wynikowego.
    # Wcześniej `base["models"][1:]` przechodziło nietknięte — razem z zadaniem,
    # które łatka właśnie dokończyła.
    scalone_inne = 0
    for m in base["models"][1:]:
        nazwa = m["name"]
        if nazwa not in zadania_modeli:
            continue
        q_inne = m.get("quality")
        if not isinstance(q_inne, dict):
            continue
        rekordy = [zadania_modeli[nazwa][k] for k in kolejnosc_modeli[nazwa]]
        if not rekordy:
            continue
        # Przeliczenie tą samą funkcją co przebieg — inaczej `pct` zostałby
        # z przebiegu sprzed łatki, mimo zmienionych rekordów.
        m["quality"] = {**q_inne, **quality_mod.summarize(
            rekordy, aborted=int(q_inne.get("aborted_tasks") or 0))}
        scalone_inne += 1

    _odswiez_wersje_zestawu(base, [args.base, *args.patch])
    _meta_out = base.setdefault("meta", {})
    _meta_out["schema_version"] = SCHEMA_VERSION
    _meta_out["run_spec_ids"] = sorted(spec_ids_from_document(base))
    save_json(base, args.out)
    if scalone_inne:
        print(f"Scalono {len(tasks)} zadań ({len(scored)} ocenionych) -> {args.out} "
              f"(+ {scalone_inne} innych modeli)")
    else:
        print(f"Scalono {len(tasks)} zadań ({len(scored)} ocenionych) -> {args.out}")
    print(f"WYNIK: {q_new['pct']:.2f}%  ({q_new['score']:.2f}/{q_new['max']:.2f} pkt ważonych)")
    for dom, v in sorted(q_new["by_domain"].items(), key=lambda kv: -kv[1]["pct"]):
        print(f"  {dom:18} {v['pct']:6.2f}%  n={v['count']}")
    if args.report:
        write_markdown(base, args.report)
        print(f"Raport: {args.report}")
    return 0


# -------------------------------------------------------------------- merge
def _klucz_modelu(entry: dict) -> tuple:
    """Tożsamość modelu przy scalaniu: nazwa + adres serwera.

    Sama `name` nie wystarcza: dwa różne serwery mogą wystawić model o tej samej
    nazwie (np. `bielik` na porcie 8080 i na 8081) — to NIE jest ten sam model
    i nie wolno ich scalić. Gdy `config` nie ma, zostaje sama nazwa.
    """
    base = ((entry.get("config") or {}).get("base_url")) or ""
    return (str(entry.get("name") or "").strip().lower(), str(base).strip().rstrip("/").lower())


def _scal_wpisy(merged: list[dict], wpisy: list[dict]) -> tuple[int, int]:
    """Dokłada wpisy do listy, łącząc te same modele z różnych przebiegów.

    Reguła: **pomiary nigdy się nie mieszają**. Warstwa, którą wpis już ma, zostaje
    nietknięta — nawet jeśli nowy plik ma dla niej inny wynik. Scalenie dwóch
    różnych pomiarów tej samej warstwy dałoby liczbę, której nie zmierzył żaden
    przebieg. Uzupełniane są tylko warstwy PUSTE, czyli dokładnie ten przypadek,
    dla którego `merge` istnieje: osobno puszczona wydajność, osobno jakość.

    Zwraca (liczba nowych wpisów, liczba uzupełnionych warstw).
    """
    indeks = {_klucz_modelu(m): m for m in merged}
    nowych = 0
    uzupelnionych = 0
    for wpis in wpisy:
        klucz = _klucz_modelu(wpis)
        cel = indeks.get(klucz)
        if cel is None:
            indeks[klucz] = wpis
            merged.append(wpis)
            nowych += 1
            continue
        for warstwa in ("speed", "quality", "swe"):
            if not cel.get(warstwa) and wpis.get(warstwa):
                cel[warstwa] = wpis[warstwa]
                uzupelnionych += 1
        # `errors` z przebiegu, w którym warstwa padła, przestaje być aktualne,
        # gdy inny przebieg tę warstwę policzył. Bez tego werdykt pokazywałby
        # „BŁĄD" mimo kompletu danych.
        if not cel.get("errors") and wpis.get("errors"):
            cel["errors"] = list(wpis["errors"])
        for pole in ("config", "timings", "source", "path", "quant", "file"):
            if not cel.get(pole) and wpis.get(pole):
                cel[pole] = wpis[pole]
    return nowych, uzupelnionych


def cmd_merge(args) -> int:
    from .report import save_json, write_markdown

    merged: list[dict] = []
    meta: dict | None = None
    metadane: list[dict] = []
    uzupelnionych = 0
    for path in args.json_files:
        if not os.path.exists(path):
            print(f"BŁĄD: nie ma pliku {path}")
            return 2
        # Pusty albo uszkodzony plik dawał surowy traceback („Expecting value:
        # line 1 column 1") i kod wyjścia 1 — bez wskazania, KTÓRY to plik.
        # Przy scalaniu kilku przebiegów to zgadywanka.
        try:
            with open(path, "r", encoding="utf-8") as fh:
                data = json.load(fh)
        except (OSError, UnicodeDecodeError) as exc:
            print(f"BŁĄD: nie mogę odczytać {path}: {type(exc).__name__}: {exc}")
            return 2
        except json.JSONDecodeError as exc:
            print(f"BŁĄD: {path} nie jest poprawnym JSON-em: {exc}")
            return 2
        if not isinstance(data, dict):
            print(f"BŁĄD: {path} zawiera {type(data).__name__}, oczekiwano obiektu z 'models'")
            return 2
        # Metadane zbieramy ze WSZYSTKICH plików (wada #39). Wcześniej było
        # `meta = meta or data.get("meta")` — obowiązywał wyłącznie plik pierwszy.
        # Przy `merge` przebiegu z rana i wieczornego raport twierdził, że wszystko
        # zmierzono `started`/`finished`/`host`/`settings` z pliku pierwszego,
        # a warstwa z drugiego pliku była mierzona w INNYCH warunkach
        # (zmierzone: temperature 0,0 vs 0,7, inna maszyna, 12 h różnicy).
        metadane.append(data.get("meta") if isinstance(data.get("meta"), dict) else {})
        meta = meta or data.get("meta")
        wpisy = data.get("models") or []
        if not isinstance(wpisy, list):
            print(f"BŁĄD: {path}: 'models' ma typ {type(wpisy).__name__}, oczekiwano listy")
            return 2
        # Element listy musi być obiektem: `models: ["tekst"]` albo `null` wywalało
        # `AttributeError: 'str' object has no attribute 'get'` w `_entry_layers`
        # i w `report.write_markdown` — surowym tracebackiem, bez wskazania pliku.
        zle = [i for i, m in enumerate(wpisy) if not isinstance(m, dict)]
        if zle:
            print(f"BŁĄD: {path}: 'models[{zle[0]}]' ma typ {type(wpisy[zle[0]]).__name__}, "
                  f"oczekiwano obiektu (błędnych wpisów: {len(zle)})")
            return 2
        # To samo dla `quality`: string zamiast obiektu kładł raport w `write_markdown`.
        zle_q = [m.get("name") for m in wpisy
                 if m.get("quality") is not None and not isinstance(m.get("quality"), dict)]
        if zle_q:
            print(f"BŁĄD: {path}: 'quality' nie jest obiektem w wpisach: {zle_q[:3]}")
            return 2
        # UWAGA: wcześniej było `merged.extend(wpisy)` — ten sam model z dwóch
        # przebiegów dawał DWA wiersze w raporcie. Przy dwóch pełnych przebiegach
        # (typowe `merge results/bench-*.json` z README) tabela pokazywała model
        # dwa razy, a werdykt „Najlepszy: bielik” porównywał bielika z bielikiem.
        # Zmierzone: 2 pliki × 1 model → 2 puste wiersze i „Brak danych do werdyktu”.
        _, uzup = _scal_wpisy(merged, wpisy)
        uzupelnionych += uzup
    out_md = args.out or os.path.join("results", "scalony.md")
    # Zakres czasu i warunki: jeśli pliki się różnią, wynik NIE jest jednolitym
    # przebiegiem — raport musi to pokazać, a nie podstawić wartości z pliku #1.
    meta_scalona = _scal_metadane(metadane, meta or {})
    results = {"meta": {**meta_scalona, "layers": sorted({l for m in merged for l in _entry_layers(m)})},
               "models": merged}
    # ── #86: `merge` świadomie ŁĄCZY różne przebiegi (osobne warstwy), więc
    # nie blokuje jak `resume` — ale musi wymienić WSZYSTKIE RunSpeci, z
    # których powstał raport. Bez tego scalony plik udawał jeden pomiar.
    from .runspec import SCHEMA_VERSION as _SV, spec_ids_from_document
    _ids = spec_ids_from_document(results)
    if _ids:
        results["meta"]["run_spec_ids"] = sorted(_ids)
    results["meta"]["schema_version"] = max(
        [int(m.get("schema_version") or 1) for m in metadane
         if isinstance(m.get("schema_version"), int)] + [_SV])
    # Ten sam problem co w `resume`: `meta` idzie z pierwszego pliku.
    _odswiez_wersje_zestawu(results, list(args.json_files))
    if args.json_out:
        save_json(results, args.json_out)
    write_markdown(results, out_md)
    if uzupelnionych:
        print(f"Scalono {len(merged)} wpisów modeli ({uzupelnionych} warstw uzupełnionych "
              f"z późniejszych plików) -> {out_md}")
    else:
        print(f"Scalono {len(merged)} wpisów modeli -> {out_md}")
    return 0


def _odswiez_wersje_zestawu(dokument: dict, pliki: list[str]) -> None:
    """Wpisz do `meta` AKTUALNĄ wersję zestawu i oznacz rozjazd wobec źródeł.

    Scalenie (`resume`) i łączenie (`merge`) biorą `meta` z pliku bazowego.
    Bez odświeżenia wynik twierdzi, że zmierzono go zestawem, którego już nie ma —
    a to najgorszy rodzaj cichej nieprawdy, bo wygląda na poprawną metadaną.
    """
    import json as _json

    try:
        from .tasks_version import compute_manifest, oznacz_rozjazd
    except Exception:
        return

    meta = dokument.setdefault("meta", {})
    try:
        manifest = compute_manifest()
    except Exception as exc:          # wersjonowanie nie może wywalić scalania
        meta["tasks_version_error"] = f"{type(exc).__name__}: {exc}"[:200]
        return

    meta.update({
        "tasks_count": manifest["task_count"],
        "tasks_content_hash": manifest["content_hash"],
        "tasks_rubric_hash": manifest["rubric_hash"],
        "tasks_set_hash": manifest["set_hash"],
        "tasks_set_label": manifest["set_label"],
    })

    # Rozjazd liczony wobec KAŻDEGO źródła — scalenie plików z różnych wydań
    # zestawu jest czasem konieczne, ale musi być widoczne w wyniku.
    rozjazdy = {}
    for sciezka in pliki:
        try:
            with open(sciezka, encoding="utf-8") as fh:
                d = _json.load(fh)
        except Exception:
            continue
        r = oznacz_rozjazd(d, manifest)
        if r.get("zmienil_sie"):
            rozjazdy[os.path.basename(sciezka)] = r.get("powod") or "inny zestaw"
    if rozjazdy:
        meta["tasks_drift"] = rozjazdy


def _scal_metadane(wszystkie: list[dict], pierwsza: dict) -> dict:
    """Scala `meta` z wielu plików: zakres czasu zamiast daty z pliku #1.

    Reguła: `started` = najwcześniejszy, `finished` = najpóźniejszy. Przy jednym
    pliku wynik jest identyczny jak wcześniej (kompatybilność). `host` i `settings`
    NIE są uśredniane ani podmieniane — jeśli pliki się różnią, wstawiamy jawne
    ostrzeżenie, bo uśredniona temperatura albo „wolniejsza maszyna” byłyby
    liczbami, których nikt nie zmierzył.
    """
    meta = dict(pierwsza)
    starty = [m.get("started") for m in wszystkie if isinstance(m.get("started"), str)]
    konce = [m.get("finished") for m in wszystkie if isinstance(m.get("finished"), str)]
    if starty:
        meta["started"] = min(starty)
    if konce:
        meta["finished"] = max(konce)
    if len(wszystkie) > 1:
        def _warianty(pole):
            wart = [json.dumps(m.get(pole), sort_keys=True, ensure_ascii=False)
                    for m in wszystkie if m.get(pole) is not None]
            return sorted(set(wart))

        hosty = _warianty("host")
        ustawienia = _warianty("settings")
        if len(hosty) > 1:
            meta["host"] = {"platform": "różne maszyny w scalonych plikach"}
            meta["host_variants"] = len(hosty)
        if len(ustawienia) > 1:
            meta["settings_variants"] = len(ustawienia)
            # zostawiamy ustawienia z pliku #1, ale raport ma o tym powiedzieć
            meta["settings_note"] = (f"scalono {len(ustawienia)} różne zestawy ustawień "
                                     f"(temperatura/seed mogą się różnić między plikami)")
    return meta


def _entry_layers(entry: dict) -> list[str]:
    return [
        layer
        for layer, key in (("speed", "speed"), ("quality", "quality"), ("swe", "swe"))
        if entry.get(key)
    ]


def main(argv: list[str] | None = None) -> int:
    # Windows: konsola potrafi miec cp1250 — nie wywalaj sie na znakach spoza kodowania
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except Exception:
            pass
    parser = build_parser()
    args = parser.parse_args(argv)
    # `--layers` ma `default=None`, bo `action="extend"` dopisywałby do listy domyślnej.
    # Puste/nieobecne = wszystkie warstwy (zachowanie sprzed zmiany).
    if getattr(args, "layers", None) is None:
        args.layers = list(LAYERS)
    handlers = {
        "sandbox": cmd_sandbox,
        "answers": cmd_answers,
        "doctor": cmd_doctor,
        "list": cmd_list,
        "run": cmd_run,
        "report": cmd_report,
        "autobench": cmd_autobench,
        "merge": cmd_merge,
        "resume": cmd_resume,
    }
    return handlers[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
