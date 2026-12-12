"""CLI: doctor / list / run / report."""
from __future__ import annotations

import argparse
import json
import os
import sys

from . import __version__
from .client import LLMClient, context_reset_confirmed
from .config import (DEFAULT_MODELS_PATH, LAYERS as _LAYERS, REASONING_BUDGETS,
                     REASONING_EFFORTS, ConfigError, load_models, load_settings)
from .mini_repos import SUITE
from .report import write_markdown
from .tasks import TASKS, categories as task_categories

# Zachowaj publiczny typ z wcześniejszego CLI; wspólna definicja pochodzi z config.
LAYERS = list(_LAYERS)


# Re-eksport dawnych nazw; walidatory typów utrzymujemy osobno od parsera.
from .cli_types import (_bezpieczny_klucz_polecenia, _dodatnia_liczba,
                        _liczba_jobs, _ostrzez_o_braku_ustawien, _skonczona_temperatura,
                        _ostrzez_rozne_typy_rownych_nazw)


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
    r.add_argument("--speed-runs", type=_dodatnia_liczba, default=5,
                   help="dodatnia liczba powtórzeń pomiaru szybkości (domyślnie 5)")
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
    r.add_argument("--swe-steps", type=_dodatnia_liczba, default=None,
                   help="dodatni budżet kroków agenta (domyślnie 12)")
    r.add_argument("--temperature", type=_skonczona_temperatura, default=None, help="nadpisz temperature")
    r.add_argument("--seed", type=int, default=None, help="nadpisz seed")
    r.add_argument("--reasoning-effort", choices=REASONING_EFFORTS,
                   help="nadpisz poziom rozumowania dla całego przebiegu (jeśli serwer obsługuje)")
    r.add_argument("--dry-run", action="store_true", help="pokaż plan bez wykonywania zapytań")
    r.add_argument("--continue-on-errors", action="store_true",
                   help="nie przerywaj serii po 3 kolejnych błędach serwera (domyślnie przerywa, by nie tracić czasu)")
    r.add_argument("--max-tokens-cap", type=_dodatnia_liczba, default=None,
                   help="sufit bazowego budżetu zadania przed doliczeniem rozumowania")
    r.add_argument("-v", "--verbose", action="store_true")
    r.add_argument("-q", "--quiet", action="store_true",
                   help="bez linii postępu (tylko podsumowanie)")
    r.add_argument("--no-color", action="store_true",
                   help="wyłącz kolory w logu postępu (przydatne przy zapisie do pliku)")
    r.add_argument("--no-shuffle", action="store_true",
                   help="zostaw kolejność zadań z rejestru (dziedzinami) zamiast "
                        "przemieszać je tak, by koszt był równo rozłożony. "
                        "Przydatne do porównania z dawnymi przebiegami")
    r.add_argument("--shuffle-seed", type=int, default=None, metavar="S",
                   help="ziarno przemieszania (domyślnie z ustawień, zwykle 42; "
                        "ta sama liczba daje identyczną kolejność dla tego samego planu)")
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
                    help="nie szukaj już uruchomionych serwerów; uruchom nowy (nie zatrzymuje istniejących)")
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
                    help="opcja zachowana dla zgodności składni; nie znosi wymogu planu i "
                         "deklaracji RunSpec dla każdego modelu")

    mg = sub.add_parser("merge", parents=[common], help="scal kilka plików bench-*.json w jeden raport")
    mg.add_argument("json_files", nargs="+", help="pliki JSON z wynikami")
    mg.add_argument("--out", default=None, help="docelowy plik .md (domyślnie ./results/scalony.md)")
    mg.add_argument("--compare-pair", nargs=2, metavar=("MODEL_A", "MODEL_B"),
                    help="para ustalona przed oceną; brak korekty między parami")
    mg.add_argument("--json-out", default=None, help="opcjonalny scalony plik JSON")
    mg.add_argument("--allow-legacy", action="store_true",
                    help="(#89) pozwól zestawić historyczne pliki bez RunSpecu lub "
                         "wymieszać je z plikiem z deklaracją RunSpecu — domyślnie ZABRONIONE")
    mg.add_argument("--allow-mixed", action="store_true",
                    help="(#89) pozwól zestawić pliki o RÓŻNYCH deklaracjach planu, "
                         "gradera, schematu lub ustawień — domyślnie ZABRONIONE")

    # ---------------------------------------------------------------- report
    rp = sub.add_parser("report", parents=[common], help="wygeneruj raport Markdown z pliku wyników JSON")
    rp.add_argument("json_file", help="plik bench-*.json")
    rp.add_argument("--out", default=None, help="docelowy plik .md")
    rp.add_argument("--compare-pair", nargs=2, metavar=("MODEL_A", "MODEL_B"),
                    help="para ustalona przed oceną; brak korekty między parami")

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
        _ostrzez_o_braku_ustawien(args.settings_file)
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
        client = LLMClient(model.base_url, model.api_key, timeout=min(settings.timeout_s, 60),
                           reasoning_effort=getattr(settings, "reasoning_effort", None))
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
                    "supported": context_reset_confirmed(reset_info),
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
                    print(f"        erase wszystkich slotów: zadeklarowane przez serwer ({', '.join(ctx['methods'][:2])}); "
                          "nie jest to niezależny audyt pamięci")
                else:
                    print("        czyszczenie kontekstu: brak potwierdzenia erase wszystkich slotów")
                    if ctx.get("unsupported"):
                        print(f"          powód: {ctx['unsupported'][:100]}")
                    print("          Nowa rozmowa nie potwierdza izolacji KV; wysłanie i obsługa "
                          "cache_prompt zależą od endpointu i serwera.")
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
        _ostrzez_o_braku_ustawien(args.settings_file)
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
    if getattr(args, "reasoning_effort", None) is not None:
        settings.reasoning_effort = args.reasoning_effort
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
        if settings.reasoning_effort is not None:
            print(f"  reasoning_effort={settings.reasoning_effort} "
                  f"reasoning_budget_tokens={REASONING_BUDGETS[settings.reasoning_effort]}")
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
# Re-eksport dla dotychczasowych użytkowników CLI.
from .result_reader import (_klucze_bledow, _liczba_sygnalow_sse, _sprawdz_kontenery_merge,
                            _sprawdz_niekolidujace_sciezki, _wczytaj_json, _wczytaj_wynik,
                            _mianownik_niezgodny_z_planem, _sprawdz_pola_odpowiedzi)


def cmd_report(args) -> int:
    try:
        results = _wczytaj_wynik(args.json_file)
        out = args.out or os.path.splitext(args.json_file)[0] + ".md"
        _sprawdz_niekolidujace_sciezki([args.json_file, out])
    except ValueError as exc:
        print(f"BŁĄD: {exc}")
        return 2
    pair = getattr(args, "compare_pair", None)
    if pair:
        from .v3.reporter import comparison_report
        probe = comparison_report(results, pair=tuple(pair))
        if not probe.get("dostepne"):
            print(f"BŁĄD porównania: {probe.get('powod')}")
            return 2
        write_markdown(results, out, comparison_pair=tuple(pair), comparison_precomputed=probe)
    else:
        write_markdown(results, out)
    print(f"Zapisano raport: {out}")
    return 0


# ---------------------------------------------------------------- autobench
def cmd_autobench(args) -> int:
    from .autobench import autobench
    from .server_ctl import BenchManagedArgumentError

    try:
        _ostrzez_o_braku_ustawien(args.settings_file)
        settings = load_settings(args.settings_file)
    except ConfigError as exc:
        # Ta sama luka co w `doctor`: zly `settings.yaml` wywalal autobench
        # surowym tracebackiem, zamiast powiedziec, ktory klucz jest zly.
        print(f"BŁĄD konfiguracji: {exc}")
        return 2
    outdir = args.output or settings.results_dir
    os.makedirs(outdir, exist_ok=True)
    # Dziecko ma inny cwd. Przekaż jawny plik rodzica jako absolutną ścieżkę;
    # późniejsze opcje bench_args nadal mogą wskazać inny plik lub nadpisania.
    # _flatten_args używa shlex.split również dla pojedynczych elementów.
    import shlex
    bench_args = list(args.bench_args or [])
    if args.settings_file:
        bench_args.insert(0, shlex.quote(f"--settings-file={os.path.abspath(args.settings_file)}"))
    try:
        autobench(
            models_dir=args.models_dir,
            base_args=args.base_args,
            llama_server=args.llama_server,
            layers=args.layers,
            outdir=outdir,
            settings=settings,
            timeout_s=args.timeout,
            bench_args=bench_args,
            threads=args.threads,
            ctx=args.ctx,
            only=args.only,
            limit=args.limit,
            keep_servers=args.keep_servers,
            skip_loaded=not args.restart_loaded,
            dry_run=args.dry_run,
            extra_server_args=list(args.extra_server_args or []),
        )
    except (FileNotFoundError, SystemExit, BenchManagedArgumentError) as exc:
        print(f"BŁĄD: {exc}")
        return 2
    return 0


# ------------------------------------------------------------------ sandbox
def cmd_sandbox(args) -> int:
    """(#90) Delegacja do `sandbox_check` — parser CLI zostaje cienki (#88)."""
    from .sandbox_check import cmd_sandbox as _sprawdz
    return _sprawdz(args)


# ------------------------------------------------------------------ answers
def cmd_answers(args) -> int:
    from .answers_report import write_csv, write_details

    try:
        results = _wczytaj_wynik(args.json_file)
    except ValueError as exc:
        print(f"BŁĄD: {exc}")
        return 2
    if args.errors_only:
        # Bezpieczne klucze są deduplikowane; pominięte rekordy liczone osobno.
        try:
            keys, brak_klucza = _klucze_bledow(results)
        except ValueError as exc:
            print(f"BŁĄD: {exc}")
            return 2
        sygnaly_sse = _liczba_sygnalow_sse(results)
        if brak_klucza:
            print(f"Uwaga: {brak_klucza} rekordów z błędem nie ma użytecznego klucza; "
                  "lista może być niekompletna. Sprawdź plik wyników.")
        if sygnaly_sse:
            print(f"Uwaga: {sygnaly_sse} zapisanych rekordów ma sygnał SSE w kanale B. "
                  "To nie jest rozstrzygnięcie błędu ani lista zadań do dokończenia; "
                  "sprawdź JSON, raport i logi serwera.")
        if not keys:
            if brak_klucza:
                print("Brak kluczy pozwalających utworzyć polecenie dokończenia.")
            elif sygnaly_sse:
                print("Brak zadań sklasyfikowanych z błędem infrastruktury. "
                      "Sygnał SSE wymaga osobnej weryfikacji.")
            else:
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
    try:
        _sprawdz_pola_odpowiedzi(results, args.json_file)
        _sprawdz_niekolidujace_sciezki([args.json_file, out_md, out_csv])
    except ValueError as exc:
        print(f"BŁĄD: {exc}")
        return 2
    write_details(results, out_md, max_answer_chars=args.max_answer, only_wrong=args.only_wrong)
    write_csv(results, out_csv)
    print(f"Zapisano: {out_md}")
    print(f"Zapisano: {out_csv}")
    return 0


# ------------------------------------------------------------------- resume
def cmd_resume(args) -> int:
    """Scala zadania tego samego modelu z kilku przebiegów.

    Przy konflikcie klucza istniejący rekord z `error: true` ustępuje łatce
    bez błędu tylko po walidacji wejścia. `error`, jeżeli zapisano, to boolean;
    rekord bez błędu wymaga liczbowego `score` z zakresu [0, 1]. Poprawny format
    nie potwierdza realnej odpowiedzi ani merytorycznej poprawności oceny.

    Wersja declared-plan-v1 liczy pokrycie każdego modelu względem jego
    zadeklarowanego planu; przy brakujących lub sprzecznych deklaracjach
    odmawia scalenia przed zapisem, również z --allow-legacy. Równe deklaracje
    nie uwierzytelniają pochodzenia ani nie dowodzą poprawności pomiaru.
    """
    from .report import save_json, render_markdown, save_markdown
    from . import quality as quality_mod
    from .runspec import SCHEMA_VERSION, spec_ids_from_document, state_for_record
    from .resume_coverage import (validate_document, apply_coverage, validate_score_aggregates,
                                  preserve_ref_declarations)

    if args.report:
        try:
            wejscia = [args.base, *args.patch, args.out]
            _sprawdz_niekolidujace_sciezki([*wejscia, args.report], first_output=len(wejscia))
        except ValueError as exc:
            print(f"BŁĄD: {exc}")
            return 2

    def _load(path: str) -> dict:
        # Każdy z tych plików może być pusty albo urwany (przebieg przerwany w
        # trakcie zapisu). Wcześniej leciał surowy `JSONDecodeError` bez nazwy
        # pliku, a `models` o złym typie dawało `AttributeError: 'str' object
        # has no attribute 'get'` — komunikat, z którego nie wynika nic.
        data = _wczytaj_json(path, unique_keys=True)
        if not isinstance(data, dict):
            raise ValueError(f"{path} zawiera {type(data).__name__}, oczekiwano obiektu")
        if "meta" in data and not isinstance(data["meta"], dict):
            raise ValueError(f"{path}: 'meta' nie jest obiektem")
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
            return {"models": [{"name": data.get("model"), "quality": {
                **quality, "tasks": data["tasks"]}}]}
        return data

    refs_porownawcze: dict = {}
    try:
        base = _load(args.base)
        plany = validate_document(base, args.base, known_refs=refs_porownawcze)
    except ValueError as exc:
        print(f"BŁĄD: {exc}")
        return 2
    # validate_document sprawdza wszystkie modele przed operacją. Zachowujemy
    # informację, że inne liczniki, stany i pochodzenie mogą być niespójne.
    if len(base["models"]) > 1:
        print("UWAGA: resume wielu modeli może pozostawić niespójne liczniki, stany "
              "lub pochodzenie; sprawdź je osobno dla każdego modelu. "
              "Reguły scalania rekordów pozostają bez zmian")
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

    # (#10) Wspólny mianownik: zapamiętaj status piaskownicy pliku bazowego,
    # żeby odróżnić dokończenie TEGO SAMEGO przebiegu od łatki z innej maszyny.
    from .sandbox_stamp import status_id_z_dokumentu
    _baz_sid = status_id_z_dokumentu(base)

    łatki: list[dict] = []
    zapisane_v3 = {m["name"]: m["quality"].get("v3") for m in base["models"]}
    konflikty_sse = 0
    for path in args.patch:
        if not os.path.exists(path):
            print(f"BŁĄD: nie ma pliku {path}")
            return 2
        try:
            data = _load(path)
            validate_document(data, path, plany, known_refs=refs_porownawcze)
        except ValueError as exc:
            print(f"BŁĄD: {exc}")
            return 2
        # Niezgodna deklaracja statusu izolacji: ostrzeżenie, nie uwierzytelnienie.
        _lat_sid = status_id_z_dokumentu(data)
        if _baz_sid and _lat_sid and _lat_sid != _baz_sid:
            # Pełne `status_id` — skrót `[:12]` ucinał właśnie wyróżnik
            # (`sbx-maszyna-A` vs `sbx-maszyna-B` wyglądały identycznie).
            print(f"UWAGA: {path}: inna piaskownica ({_lat_sid!r} vs "
                  f"{_baz_sid!r} w {args.base}) — łatka pochodzi z innych "
                  f"warunków izolacji; wynik nie ma jednego mianownika")
        łatki.extend(m["quality"] for m in data["models"] if m["name"] == entry["name"])
        for m in data["models"]:
            # Walidator wcześniej potwierdził nazwę, plan i każde zadanie.
            nazwa = m["name"]
            if zapisane_v3[nazwa] != m["quality"].get("v3"):
                zapisane_v3[nazwa] = None
            docelowy = merged if nazwa == entry["name"] else zadania_modeli[nazwa]
            kolejnosc = order if nazwa == entry["name"] else kolejnosc_modeli[nazwa]
            for t in m["quality"]["tasks"]:
                if (t["key"] in docelowy and
                        (t.get("channel_b_sse_error_event") is True or
                         docelowy[t["key"]].get("channel_b_sse_error_event") is True)):
                    konflikty_sse += 1
                if t["key"] not in docelowy:
                    docelowy[t["key"]] = t
                    kolejnosc.append(t["key"])
                elif docelowy[t["key"]].get("error") and not t.get("error"):
                    docelowy[t["key"]] = t          # błąd ustępuje realnej odpowiedzi

    if konflikty_sse:
        print(f"UWAGA: {konflikty_sse} konfliktów rekordów z sygnałem SSE. "
              "Sygnał nie zmienia reguły wyboru; mógł pozostać albo zostać "
              "odrzucony. Sprawdź oryginały, wynik i logi serwera.")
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

    def _podsumuj(rekordy, *, aborted, nazwa):
        try:
            return quality_mod.summarize(rekordy, aborted=aborted)
        except (TypeError, ValueError, OverflowError, KeyError) as exc:
            # Nie pokazujemy wartości z rekordów (mogą zawierać wrażliwe dane).
            print(f"BŁĄD: nie można przeliczyć podsumowania modelu {nazwa!r} "
                  f"({type(exc).__name__}); sprawdź dane i kod podsumowania")
            return None

    q_new = _podsumuj(tasks, aborted=anulowane, nazwa=entry["name"])
    if q_new is None:
        return 2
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
                 "runspec_path", "planned_keys", "states", "sandbox_status"):
        if pole in q and q[pole] is not None:
            q_new[pole] = q[pole]
    if not q_new.get("run_spec_id"):
        for z in łatki:
            if isinstance(z, dict) and z.get("run_spec_id"):
                for pole in ("run_spec_id", "run_spec_ref", "runspec_path",
                             "planned_keys", "states", "states_schema", "schema_version"):
                    if pole in z and z[pole] is not None:
                        q_new.setdefault(pole, z[pole])
                if z.get("sandbox_status") and not q_new.get("sandbox_status"):
                    q_new["sandbox_status"] = z["sandbox_status"]
                break
    if isinstance(q_new.get("states"), dict):
        for t in tasks:
            k = t.get("key")
            if k in q_new["states"]:
                q_new["states"][k] = state_for_record(t)
    apply_coverage(q_new, tasks, plany[entry["name"]]["plan"])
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
            print("BŁĄD: jeden z modeli nie ma żadnych rekordów po scaleniu")
            return 2
        # Przeliczenie tą samą funkcją co przebieg — inaczej `pct` zostałby
        # z przebiegu sprzed łatki, mimo zmienionych rekordów.
        summary_inne = _podsumuj(rekordy, aborted=int(q_inne.get("aborted_tasks") or 0),
                                 nazwa=nazwa)
        if summary_inne is None:
            return 2
        m["quality"] = {**q_inne, **summary_inne}
        if isinstance(m["quality"].get("states"), dict):
            for t in rekordy:
                if t["key"] in m["quality"]["states"]:
                    m["quality"]["states"][t["key"]] = state_for_record(t)
        apply_coverage(m["quality"], rekordy, plany[nazwa]["plan"])
        scalone_inne += 1

    # Zachowaj niepoświadczone deklaracje także z łatek, by kolejne wywołanie
    # potrafiło wykryć sprzeczność. Nie przenosimy ścieżek z łatek.
    for m in base["models"]:
        declared = plany[m["name"]]
        preserve_ref_declarations(m["quality"], declared["id"], declared["plan"], refs_porownawcze)
        # `summarize` opisuje bieżące ENV, nie historię wejść. Zachowujemy
        # wyłącznie wspólną deklarację źródeł; brak/rozjazd zostaje nieznany.
        saved = zapisane_v3[m["name"]]
        summary = m["quality"]
        for field in ("v3", "v3_protocol", "v3_interface_version"):
            summary.pop(field, None)
        if isinstance(saved, dict):
            summary["v3"] = saved
            for field in ("protocol", "interface_version"):
                if isinstance(saved.get(field), str):
                    summary[f"v3_{field}"] = saved[field]

    # Skończone score mogą mimo to przepełnić sumę, wagę lub procent.
    # Sprawdzamy wszystkie modele po podsumowaniu, lecz przed dowolnym zapisem.
    try:
        for m in base["models"]:
            validate_score_aggregates(m["quality"], m["name"])
    except ValueError as exc:
        print(f"BŁĄD: {exc}")
        return 2

    _odswiez_wersje_zestawu(base, [args.base, *args.patch])
    _meta_out = base.setdefault("meta", {})
    _meta_out["schema_version"] = SCHEMA_VERSION
    _meta_out["run_spec_ids"] = sorted(spec_ids_from_document(base))
    # (#10) `resume` to dokończenie jednego przebiegu na jednej maszynie:
    # zachowaj status z pliku bazowego, a gdy go nie ma (starszy format) —
    # dopisz status maszyny, na której kończymy. Plik wynikowy zawsze go ma.
    from .sandbox_stamp import ensure_sandbox_status
    ensure_sandbox_status(_meta_out)
    # Renderowanie może się wyłożyć na wadliwych danych spoza walidacji planu.
    # Przed zapisem JSON oblicz cały opcjonalny Markdown; nadal nie jest to
    # transakcja obu plików i sam zapis któregokolwiek może później zawieść.
    markdown = None
    if args.report:
        try:
            markdown = render_markdown(base)
        except Exception as exc:
            print(f"BŁĄD: nie można przygotować raportu ({type(exc).__name__}); "
                  "żaden plik wynikowy nie został zapisany")
            return 2
    save_json(base, args.out)
    if scalone_inne:
        print(f"Scalono {len(tasks)} zadań ({len(scored)} ocenionych) -> {args.out} "
              f"(+ {scalone_inne} innych modeli)")
    else:
        print(f"Scalono {len(tasks)} zadań ({len(scored)} ocenionych) -> {args.out}")
    # PUNKT 3 KONTRAKTU: przy wyniku musi stać liczba ocenionych i zaplanowanych,
    # a przy niepełnym pokryciu — że to nie jest porównywalny ranking. `pct` liczy
    # się wyłącznie z ocenionych, więc samo w sobie tego nie mówi.
    from .pokrycie import para_ocenione_zaplanowane, stan_pokrycia

    _ocen, _plan = para_ocenione_zaplanowane(q_new)
    _para = (f", ocenionych {_ocen}/{_plan}"
             if _ocen is not None and _plan is not None else "")
    _stan = stan_pokrycia(q_new)
    _adnotacja = {"niepelne": " — wynik NIEPEŁNY, nieporównywalny z pełnym",
                  "nieznane": " — pokrycie NIEZNANE (brak deklaracji planu)"}.get(_stan, "")
    print(f"WYNIK: {q_new['pct']:.2f}%  ({q_new['score']:.2f}/{q_new['max']:.2f} pkt ważonych"
          f"{_para}){_adnotacja}")
    for dom, v in sorted(q_new["by_domain"].items(), key=lambda kv: -kv[1]["pct"]):
        print(f"  {dom:18} {v['pct']:6.2f}%  n={v['count']}")
    if args.report:
        save_markdown(markdown, args.report)
        print(f"Raport: {args.report}")
    return 0


# -------------------------------------------------------------------- merge
# ── #88 (P2): logika scalania wydzielona do `localbench/merge_utils.py` ──
# ALIASY, nie kopie — `cmd_resume()`/`cmd_merge()` i testy patchujące nazwy
# w `cli` widzą dokładnie te same obiekty. Parser i komendy zostają tutaj.
from .merge_utils import (                                # noqa: E402,F401
    _klucz_modelu, _scal_wpisy, _odswiez_wersje_zestawu,
    _scal_metadane, _entry_layers,
    sprawdz_tozsamosc_merge, MergeIdentityError,       # #89: fail-closed
    tozsamosc_pliku,
)


def cmd_merge(args) -> int:
    from .report import save_json, write_markdown

    merged: list[dict] = []
    meta: dict | None = None
    metadane: list[dict] = []
    uzupelnionych = 0
    migawki: list[dict] = []                     # #89: stan PRZED mutacją przez scalanie
    for path in args.json_files:
        if not os.path.exists(path):
            print(f"BŁĄD: nie ma pliku {path}")
            return 2
        # Pusty albo uszkodzony plik dawał surowy traceback („Expecting value:
        # line 1 column 1") i kod wyjścia 1 — bez wskazania, KTÓRY to plik.
        # Przy scalaniu kilku przebiegów to zgadywanka.
        try:
            data = _wczytaj_json(path)
        except ValueError as exc:
            print(f"BŁĄD: {exc}")
            return 2
        if not isinstance(data, dict):
            print(f"BŁĄD: {path} zawiera {type(data).__name__}, oczekiwano obiektu z 'models'")
            return 2
        try:
            _sprawdz_kontenery_merge(data, path)
        except ValueError as exc:
            print(f"BŁĄD: {exc}")
            return 2
        migawki.append(tozsamosc_pliku(path, data))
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

    # ── #89 (P1): MERGE FAIL-CLOSED ──
    # #86 zablokował `resume`; `merge` wciąż składał tabelę z dowolnych plików
    # `quality`. Teraz kontrolujemy deklaracje planu, gradera, schematu i
    # ustawień; ich zgodność nie dowodzi pochodzenia. Odmowa przed zapisem nie
    # zostawia ani `scalony.md`, ani `scalony.json`.
    try:
        tozsamosc = sprawdz_tozsamosc_merge(
            migawki=migawki,
            allow_legacy=bool(getattr(args, "allow_legacy", False)),
            allow_mixed=bool(getattr(args, "allow_mixed", False)),
        )
    except MergeIdentityError as exc:
        print(f"BŁĄD: {exc}")
        return 2
    if tozsamosc["status"] in ("legacy", "mixed", "unverified"):
        print(f"UWAGA: scalenie bez pełnej weryfikacji tożsamości "
              f"({tozsamosc['status']}) — wynik jest zestawieniem historycznych artefaktów.")

    out_md = args.out or os.path.join("results", "scalony.md")
    try:
        wyjscia = [out_md] + ([args.json_out] if args.json_out else [])
        _sprawdz_niekolidujace_sciezki([*args.json_files, *wyjscia], first_output=len(args.json_files))
    except ValueError as exc:
        print(f"BŁĄD: {exc}")
        return 2
    # Zakres czasu i warunki: jeśli pliki się różnią, wynik NIE jest jednolitym
    # przebiegiem — raport musi to pokazać, a nie podstawić wartości z pliku #1.
    meta_scalona = _scal_metadane(metadane, meta or {})
    results = {"meta": {**meta_scalona, "layers": sorted({l for m in merged for l in _entry_layers(m)}),
                        "merge_identity": tozsamosc},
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
    pair = getattr(args, "compare_pair", None)
    if pair:
        from .v3.reporter import comparison_report
        probe = comparison_report(results, pair=tuple(pair))
        if not probe.get("dostepne"):
            print(f"BŁĄD porównania: {probe.get('powod')}")
            return 2
    if args.json_out:
        save_json(results, args.json_out)
    if pair:
        write_markdown(results, out_md, comparison_pair=tuple(pair), comparison_precomputed=probe)
    else:
        write_markdown(results, out_md)
    if uzupelnionych:
        print(f"Scalono {len(merged)} wpisów modeli ({uzupelnionych} warstw uzupełnionych "
              f"z późniejszych plików) -> {out_md}")
    else:
        print(f"Scalono {len(merged)} wpisów modeli -> {out_md}")
    return 0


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
