"""Orkiestracja: przebieg po modelach i warstwach, zbieranie wynikow, zapis."""
from __future__ import annotations

import os
import platform
import subprocess
import sys
import time

from . import __version__
from .client import LLMClient
from .config import ModelConfig, Settings
from .quality import run_quality
from .answers_report import write_csv, write_details
from .report import console_summary, save_json, write_markdown
from .speed import run_speed
from .mini_swe import run_swe
from .util import latest_enabled, now_stamp, unique_file_components
from .sandbox_stamp import ensure_sandbox_status


def _fmt_speed_postep(value, digits: int) -> str:
    """Brak pomiaru nie jest zerem; nie waliduje wartości serwera."""
    return "—" if value is None else f"{value:.{digits}f}"


def _zapisz_kopie_latest(outdir: str, results: dict) -> None:
    """Kopie `latest*` do szybkiego podglądu.

    W przebiegach uruchamianych przez `tools/uruchom_wsl.py` (`LOCALBENCH_NO_LATEST`)
    celowo NIC nie powstaje: te nazwy są nadpisywane przy każdym przebiegu, a
    mirror WSL → Windows blokuje plik w momencie nadpisania. Wyniki z sygnaturą
    czasową są zapisywane wcześniej i pozostają jedynym źródłem prawdy.
    """
    if not latest_enabled():
        return
    save_json(results, os.path.join(outdir, "latest.json"))
    write_markdown(results, os.path.join(outdir, "latest.md"))
    write_details(results, os.path.join(outdir, "latest-szczegoly.md"))
    write_csv(results, os.path.join(outdir, "latest-szczegoly.csv"))


def host_info() -> dict:
    """Sprzęt i system do nagłówka raportu.

    `/proc` istnieje tylko na Linuksie — na Windows raport pokazywał
    „Sprzęt / system: ? | RAM: ? GB”, mimo że te dane da się odczytać.
    Kolejność: najpierw /proc (dokładne, bez zależności), potem fallback
    systemowy (Windows: PowerShell → `wmic` → rejestr/`kernel32`;
    macOS: sysctl).

    Zwraca też `methods` — który poziom faktycznie zadziałał. Bez tego przy
    „?” w raporcie nie da się stwierdzić, co zawiodło (patrz B.2c w code review).
    """
    info = {
        "platform": platform.platform(),
        "python": platform.python_version(),
        "cpu_count": os.cpu_count(),
    }
    try:
        with open("/proc/cpuinfo", "r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                if line.lower().startswith("model name"):
                    info["cpu_model"] = line.split(":", 1)[1].strip()
                    break
    except OSError:
        pass
    try:
        with open("/proc/meminfo", "r", encoding="utf-8") as fh:
            for line in fh:
                if line.startswith("MemTotal"):
                    kb = int(line.split()[1])
                    info["ram_gb"] = round(kb / 1024 / 1024, 1)
                    break
    except OSError:
        pass
    metody: dict[str, str] = {}
    if not info.get("cpu_model"):
        nazwa, metoda = _cpu_model_zrodlo()
        info["cpu_model"] = nazwa or ""
        metody["cpu"] = metoda
    else:
        metody["cpu"] = "/proc/cpuinfo"
    if not info.get("ram_gb"):
        ram, metoda = _ram_gb_zrodlo()
        info["ram_gb"] = ram
        metody["ram"] = metoda
    else:
        metody["ram"] = "/proc/meminfo"
    # Skąd wzięte dane sprzętowe — potrzebne, gdy w raporcie jest „?”: bez tego
    # nie da się stwierdzić, który poziom fallbacku zawiódł (patrz B.2b w code review).
    info["methods"] = metody
    return info


def _cpu_model_fallback() -> str | None:
    """Nazwa CPU na systemach bez /proc. Puste/None, gdy nie da się ustalić."""
    return _cpu_model_zrodlo()[0]


def _cpu_model_zrodlo() -> tuple[str | None, str]:
    """(nazwa CPU, metoda) — metoda mówi, KTÓRY poziom zadziałał.

    Zwracanie samej nazwy ukrywało awarię: raport pokazywał „Sprzęt: ?” i nie
    było sposobu stwierdzić, czy zawiódł PowerShell, `wmic`, czy rejestr.
    `method` trafia do `meta.host.methods` w JSON-ie i do nagłówka raportu
    tylko wtedy, gdy cos zawiódło (zeby nie zaśmiecać normalnego wyniku).
    """
    if platform.system() == "Windows":
        # wmic jest wycofywany w Win11, więc próbujemy obu; PowerShell zawsze jest
        for cmd, metoda in (
            (["powershell", "-NoProfile", "-Command",
              "(Get-CimInstance Win32_Processor).Name"], "powershell:Win32_Processor"),
            (["wmic", "cpu", "get", "name"], "wmic:cpu"),
        ):
            try:
                out = subprocess.run(cmd, capture_output=True, text=True, timeout=20,
                                     creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            except (OSError, subprocess.SubprocessError):
                continue
            tekst = (out.stdout or "").strip()
            if not tekst:
                continue
            linie = [ln.strip() for ln in tekst.splitlines() if ln.strip() and ln.strip() != "Name"]
            if linie:
                return linie[0], metoda
        # Trzeci poziom: rejestr Windows. Nie wymaga zewnętrznego procesu, więc
        # działa tez wtedy, gdy PowerShell jest zablokowany polityka (ExecutionPolicy
        # AllSigned/Restricted) albo `wmic` już usunięto z systemu — a wtedy oba
        # powyższe warianty zwracają puste i raport pokazywał „Sprzęt: ?”.
        try:
            import winreg

            klucz = winreg.OpenKey(
                winreg.HKEY_LOCAL_MACHINE,
                r"HARDWARE\DESCRIPTION\System\CentralProcessor\0")
            with klucz:
                nazwa = winreg.QueryValueEx(klucz, "ProcessorNameString")[0]
            nazwa = str(nazwa).strip()
            if nazwa:
                return nazwa, "winreg:ProcessorNameString"
        except (ImportError, OSError):
            pass
        return None, "brak (powershell/wmic/winreg zawiodły)"
    if platform.system() == "Darwin":
        try:
            out = subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string"],
                                 capture_output=True, text=True, timeout=20)
            tekst = (out.stdout or "").strip()
            return (tekst or None), ("sysctl:machdep.cpu.brand_string" if tekst else "brak (sysctl pusty)")
        except (OSError, subprocess.SubprocessError):
            return None, "brak (sysctl niedostępny)"
    return None, f"brak (nieobsługiwany system: {platform.system()})"


def _ram_gb_fallback() -> float | None:
    """Całkowity RAM w GB na systemach bez /proc."""
    return _ram_gb_zrodlo()[0]


def _ram_gb_zrodlo() -> tuple[float | None, str]:
    """(RAM w GB, metoda) — patrz `_cpu_model_zrodlo`."""
    if platform.system() == "Windows":
        try:
            out = subprocess.run(
                ["powershell", "-NoProfile", "-Command",
                 "(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory"],
                capture_output=True, text=True, timeout=20,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            bajty = int((out.stdout or "").strip().splitlines()[-1])
            return round(bajty / 1024 ** 3, 1), "powershell:TotalPhysicalMemory"
        except (OSError, ValueError, IndexError, subprocess.SubprocessError):
            pass
        # Drugi poziom: `GlobalMemoryStatusEx` z kernel32 — bez zewnętrznego
        # procesu, wiec działa przy zablokowanym PowerShellu. Struktura musi byc
        # zadeklarowana dokładnie (dwa DWORD-y, potem DWORDLONG-i); wcześniejsza
        # wersja z tablicą `c_ulonglong` czytała `TotalPhys` spod złego offsetu.
        try:
            import ctypes

            class _MemoryStatusEx(ctypes.Structure):
                _fields_ = [
                    ("dwLength", ctypes.c_ulong),
                    ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong),
                    ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong),
                    ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong),
                    ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
                ]

            stan = _MemoryStatusEx()
            stan.dwLength = ctypes.sizeof(_MemoryStatusEx)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stan)):  # type: ignore[attr-defined]
                return round(stan.ullTotalPhys / 1024 ** 3, 1), "kernel32:GlobalMemoryStatusEx"
        except (ImportError, OSError, AttributeError):
            pass
        return None, "brak (powershell/kernel32 zawiodły)"
    if platform.system() == "Darwin":
        try:
            out = subprocess.run(["sysctl", "-n", "hw.memsize"],
                                 capture_output=True, text=True, timeout=20)
            tekst = (out.stdout or "").strip()
            if tekst:
                return round(int(tekst) / 1024 ** 3, 1), "sysctl:hw.memsize"
            return None, "brak (sysctl pusty)"
        except (OSError, ValueError, subprocess.SubprocessError):
            return None, "brak (sysctl niedostępny)"
    return None, f"brak (nieobsługiwany system: {platform.system()})"


def _settings_dict(settings: Settings, **ekstra) -> dict:
    """(#89) Wspólna migawka skalarnych pól obiektu Settings.

    RunSpec korzysta z tego samego helpera, lecz może przekazać inne
    nadpisania. Nie są tu uwzględnione wszystkie parametry warstw: np. osobny
    argument `swe_steps` nie zastępuje `settings.swe_budget_steps` w migawce.
    `ekstra` zawiera dodatkowe fakty podane przez wywołującego (`cs_compile`).
    """
    from .config import settings_snapshot
    return settings_snapshot(settings, **ekstra)


def _task_set_version() -> dict:
    """Skróty wersji zestawu pytań do `meta` (CONTENT / RUBRIC / SET).

    Liczone na miejscu, żeby plik wynikowy sam mówił, KTÓRYMI pytaniami
    zmierzono wynik — nawet gdy nikt nie zapisał manifestu. Koszt ~4 s.
    """
    try:
        from .tasks_version import compute_manifest
        m = compute_manifest()
        return {
            "tasks_count": m["task_count"],
            "tasks_content_hash": m["content_hash"],
            "tasks_rubric_hash": m["rubric_hash"],
            "tasks_set_hash": m["set_hash"],
            "tasks_set_label": m["set_label"],
        }
    except Exception as exc:
        # Wersjonowanie nie może wywalić przebiegu — ale NIE MOŻE też zniknąć
        # po cichu. Zmierzone: gdy rdzeń mieszkał w `tools/` (niepakietowanym),
        # w układzie zainstalowanego pakietu import padał z `ModuleNotFoundError`,
        # a plik wynikowy dostawał po prostu BRAK wersji i wyglądał poprawnie.
        # Ostrzeżenie na stderr sprawia, że taki stan jest widoczny od razu.
        import sys as _sys
        msg = f"{type(exc).__name__}: {exc}"[:200]
        print(f"UWAGA: nie policzono wersji zestawu pytań ({msg}) — "
              f"wynik nie będzie porównywalny z innymi przebiegami.",
              file=_sys.stderr, flush=True)
        return {"tasks_version_error": msg}


def _slug(nazwa: str) -> str:
    """Bezpieczna nazwa pliku z nazwy modelu (`a/b:c` -> `a_b_c`)."""
    import re as _re

    return _re.sub(r"[^A-Za-z0-9._-]+", "_", str(nazwa)).strip("_") or "model"


def _checkpoint_slugs(names: list[str]) -> list[str]:
    """Różne nazwy modeli w jednym przebiegu nie współdzielą checkpointu.

    Zachowujemy niekolidujące krótkie slugi; długie skracamy z hashem,
    a kolejne kolizje dostają sufiks. Rezerwujemy także późniejsze bazowe
    nazwy. Porównanie bez wielkości liter jest zachowawcze na Windows/macOS.
    To nie jest rezerwacja pliku ani ochrona przed innymi przebiegami, a limit
    komponentu nie gwarantuje zgodności z każdym systemem i ścieżką katalogu.
    """
    import hashlib

    def compact(name: str) -> str:
        base = _slug(name)
        if len(base) <= 160:
            return base
        digest = hashlib.sha256(base.encode("ascii")).hexdigest()[:16]
        return f"{base[:143]}-{digest}"

    return unique_file_components([compact(name) for name in names])


def run_all(
    models: list[ModelConfig],
    settings: Settings,
    layers: list[str],
    outdir: str,
    *,
    speed_runs: int = 5,
    speed_prompt: str | None = None,
    categories: list[str] | None = None,
    task_keys: list[str] | None = None,
    repos: list[str] | None = None,
    swe_steps: int | None = None,
    cs_compile: bool = False,
    verbose: bool = False,
    quiet: bool = False,
) -> dict:
    started = time.strftime("%Y-%m-%d %H:%M:%S")
    _t_start = time.perf_counter()
    results: dict = {
        "meta": {
            "app": "localbench",
            "version": __version__,
            "started": started,
            "finished": None,
            "layers": layers,
            "settings": _settings_dict(settings, cs_compile=bool(cs_compile)),
            "settings_schema": 1,
            "host": host_info(),
            # WERSJA ZESTAWU PYTAŃ — bez tego dwa przebiegi są nieporównywalne.
            # `version` to wersja harnessu i była do tej pory JEDYNYM znacznikiem;
            # dwa pliki w `uploads/` mają identyczne `1.0.0`, a różną liczbę zadań
            # (1455 vs 1786), więc nie dało się ustalić, czy mierzono to samo.
            # Szczegóły i znaczenie skrótów: `tools/tasks_version.py`.
            **_task_set_version(),
        },
        "models": [],
    }
    # Wartość żądana, nie dowód wykonania; None = brak override. Nie
    # serializujemy nierozpoznanych typów przekazanych przez bezpośrednie API.
    if swe_steps is None or type(swe_steps) is int:
        results["meta"]["requested_run_options"] = {"scope": "original_run_only", "swe_steps": swe_steps}
    # (#10) Jawny `sandbox_status` w KAŻDYM pliku wynikowym już od chwili
    # powstania `meta` — checkpoint `latest.json` po przerwaniu też go niesie.
    # Bez tego dwa `bench-*.json` z różnych maszyn (inne jądro, inna izolacja)
    # wyglądały identycznie i nie dało się ustalić wspólnego mianownika.
    ensure_sandbox_status(results["meta"])

    def say(msg: str, force: bool = False) -> None:
        if not quiet or force:
            print(msg, flush=True)

    # `stamp` MUSI powstać przed pętlą modeli — nazwa checkpointu go używa
    # (wada #67), żeby checkpoint trafił do TEGO SAMEGO pliku co wynik końcowy.
    os.makedirs(outdir, exist_ok=True)
    stamp = now_stamp()
    checkpoint_slugs = _checkpoint_slugs([model.name for model in models])
    effort = settings.reasoning_effort
    client_options = {"reasoning_effort": effort} if effort is not None else {}
    for idx, model in enumerate(models, 1):
        t0 = time.perf_counter()
        say(f"\n[{idx}/{len(models)}] {model.name}  @ {model.base_url}")
        entry: dict = {
            "name": model.name,
            "config": {
                "base_url": model.base_url,
                "model_id": model.served_model_name,
                "source": model.source,
                "file": model.file,
                "server_args": model.server_args,
                "skip_quality": model.skip_quality,
                "skip_swe": model.skip_swe,
            },
            "speed": None,
            "quality": None,
            "swe": None,
            "errors": [],
        }
        client = LLMClient(model.base_url, model.api_key, timeout=settings.timeout_s,
                           **client_options)
        health = client.health()
        if not (health and str(health).startswith("ok")):
            msg = (
                f"serwer {model.base_url} nie odpowiada poprawnie (health={health!r}). "
                f"Uruchom llama-server (albo LM Studio → Developer → Start Server) "
                f"na porcie {model.base_url.rsplit(':', 1)[-1]}"
            )
            entry["errors"].append(msg)
            say(f"  !! {msg}")
            entry["timings"] = {"total_s": round(time.perf_counter() - t0, 1)}
            results["models"].append(entry)
            continue

        server = client.server_info()
        # Detekcja natywnego API LM Studio (/api/v0) — RAZ na model, nie per zadanie.
        # Dzięki temu warstwa `speed` ma PRAWDZIWE statystyki silnika
        # (stats.tokens_per_second), a nie szacunek z zegara klienta.
        has_v0 = effort is None and client.lmstudio_v0()
        client.use_v0 = has_v0
        entry["server"] = {**server, "native_stats": has_v0}
        if has_v0:
            say("  statystyki: natywne LM Studio /api/v0 (tok/s i TTFT z silnika)")
        # n_ctx: llama-server podaje w /props, LM Studio tylko w /api/v0/models
        lm_models = server.get("lmstudio_models") or []
        n_ctx = server.get("n_ctx") or next(
            (m["n_ctx"] for m in lm_models if m.get("state") == "loaded"), None)
        if n_ctx is None:
            n_ctx = next((m["n_ctx"] for m in lm_models), None)
        if server:
            served = server.get("model_path") or server.get("served_models")
            if isinstance(served, list):                    # LM Studio: pokaż tylko ten wczytany
                loaded = [m["id"] for m in lm_models if m.get("state") == "loaded"]
                served = (loaded or served[:1] or ["?"])[0]
            say(f"  serwer: model={served} n_ctx={n_ctx or '?'} build={server.get('build') or '?'}")
        if isinstance(n_ctx, int) and n_ctx < 4096:
            say(f"  uwaga: serwer ma n_ctx={n_ctx} — mini-SWE potrzebuje ok. 4096+; "
                f"uruchom llama-server z większym -c, inaczej agent może ucinać się w połowie.")
        reports_template = "chat_template" in server      # LM Studio w ogóle tego nie podaje
        if reports_template and not server.get("chat_template") and not verbose:
            say("  uwaga: serwer nie raportuje szablonu czatu — jeśli odpowiedzi są dziwne, uruchom "
                "llama-server z --chat-template-file albo podaj model z wbudowanym szablonem.")

        # rozgrzewka niezależna od warstwy
        try:
            client.chat(
                model.served_model_name,
                [{"role": "user", "content": "Odpowiedz jednym słowem: gotowe."}],
                max_tokens=8, temperature=0.0, stream=False,
            )
        except Exception as exc:
            entry["errors"].append(f"rozgrzewka nieudana: {exc}")
            say(f"  !! rozgrzewka nieudana: {exc}")

        try:
            if "speed" in layers:
                say("  → wydajność...")
                entry["speed"] = run_speed(
                    client, model, settings, prompt_key=speed_prompt, runs=speed_runs
                )
                if entry["speed"].get("ok"):
                    s = entry["speed"]["summary"]
                    say(
                        f"     prefill {_fmt_speed_postep(s.get('prefill_tps'), 1)} tok/s | "
                        f"decode {_fmt_speed_postep(s.get('decode_tps'), 1)} tok/s | "
                        f"TTFT {_fmt_speed_postep(s.get('ttft_s'), 2)} s"
                    )
                else:
                    entry["errors"].append(f"speed: {entry['speed'].get('error')}")
                    say(f"     !! {entry['speed'].get('error')}")

            if "quality" in layers and not model.skip_quality:
                # Izolacja jest niezależna od dostępności kompilatorów i bibliotek.
                from .sandbox import exec_policy

                policy = exec_policy()
                if policy["mode"] == "refused":
                    say(f"  ! {policy['reason']} Zadania wykonawcze nie wejdą do mianownika.")
                # run_quality wykonuje próby dla tras wybranych w planie.
                say("  → jakość (zadania z rejestru)...")
                # Wada #67: checkpoint po każdym zadaniu. Bez tego przerwanie
                # (Ctrl+C, PermissionError, brak miejsca) gubiło CAŁĄ warstwę —
                # przebieg z Windows zostawił `"quality": {}` po 22 ocenionych
                # zadaniach, bo zapis następował dopiero na końcu.
                _ckpt = os.path.join(outdir, f"checkpoint-{stamp}-{checkpoint_slugs[idx - 1]}.json")
                entry["quality"] = run_quality(
                    client, model, settings, categories=categories, keys=task_keys, cs_compile=cs_compile,
                    max_tokens_cap=getattr(settings, "max_tokens_cap", 2400),
                    verbose=verbose,
                    progress=not quiet,          # --quiet wycisza linie postępu
                    concurrency=getattr(settings, "concurrency", 1),
                    shuffle=getattr(settings, "shuffle", True),
                    shuffle_seed=getattr(settings, "shuffle_seed", 42),
                    checkpoint_path=_ckpt,
                    runspec_dir=outdir,
                )
                entry["quality"]["checkpoint"] = _ckpt
                q = entry["quality"]
                # PUNKT 3 KONTRAKTU: przy wyniku warstwy jakości stoi para
                # ocenionych i zaplanowanych. `pct` liczy się tylko z ocenionych,
                # więc bez mianownika ta sama liczba bywa pełnym wynikiem i
                # jednym zdaniem z przerwanego przebiegu.
                from .pokrycie import para_ocenione_zaplanowane, stan_pokrycia

                _ocen, _plan = para_ocenione_zaplanowane(q)
                _para = (f", ocenionych {_ocen}/{_plan}"
                         if _ocen is not None and _plan is not None else "")
                _adnotacja = {"niepelne": " — pokrycie NIEPEŁNE",
                              "nieznane": " — pokrycie NIEZNANE"}.get(stan_pokrycia(q), "")
                say(f"     {q['score']:.2f}/{q['max']:.2f} pkt ważonych ({q['pct']:.2f}%)"
                    f"{_para}{_adnotacja}")
                # v3: samoocena jest raportowana OSOBNO i nie zmienia q['pct'].
                if q.get("self_grade_pct") is not None or q.get("self_grade_weighted_pct") is not None:
                    sr = q.get("self_grade_pct")
                    waz = q.get("self_grade_weighted_pct")
                    say(f"     samoocena (osobna): średnia {sr if sr is not None else '—'}% | "
                        f"wg skali trudności {waz if waz is not None else '—'}% | waga w rankingu 0.0")
                # DWA różne zjawiska, dwa różne komunikaty. Wcześniej oba szły
                # jako „błąd serwera/timeout”, choć przy braku kompilatora model
                # odpowiedział normalnie, a my nie mieliśmy czym sprawdzić odpowiedzi.
                if q.get("model_errors"):
                    say(f"     uwaga: {q['model_errors']} zadań bez odpowiedzi (błąd serwera/timeout) — "
                        f"nie wliczone do mianownika, oceniono {q['answered_tasks']}")
                if q.get("infra_skips"):
                    domeny = q.get("infra_reasons") or {}
                    opis = ", ".join(f"{k}: {v}" for k, v in sorted(domeny.items()))
                    say(f"     uwaga: {q['infra_skips']} zadań POMINIĘTYCH — środowisko nie mogło "
                        f"sprawdzić odpowiedzi{(' (' + opis + ')') if opis else ''} — to nie wina modelu; "
                        f"nie wliczone do mianownika")
                if q.get("grader_errors"):
                    say(f"     uwaga: {q['grader_errors']} zadań nieocenionych (błąd gradera)")
                code = (f"{q['coding_pct']:.2f}% ({q['coding_tasks']} zad.)"
                        if q.get("coding_tasks") else "brak zadań w tym przebiegu")
                lang = (f"{q['language_pct']:.2f}% ({q['language_tasks']} zad.)"
                        if q.get("language_tasks") else "brak zadań w tym przebiegu")
                say(f"     kod/debug/dane/programowanie/C#: {code} | polski+angielski: {lang}")
                if verbose:
                    for t in q["tasks"]:
                        mark = " — " if t.get("error") else "OK " if t["score"] >= 1 else f"{t['score']:.1f}"
                        say(f"       [{mark}] {t['domain']:<12} {t['key']:<26} {t['detail'][:80]}")

            if "swe" in layers and not model.skip_swe:
                say("  → mini-SWE (3 repozytoria)...")
                entry["swe"] = run_swe(
                    client, model, settings, repos=repos, max_steps=swe_steps, verbose=verbose
                )
                s = entry["swe"]
                # PUNKT 3 KONTRAKTU: `total` to repo OCENIONE (bez awarii
                # infrastruktury), więc bez planu nie widać, ile w ogóle nie wróciło.
                _plan_swe = s.get("planned_repos")
                _adnot_swe = (f", zaplanowanych {_plan_swe}"
                              + (" (pokrycie NIEPEŁNE)"
                                 if isinstance(_plan_swe, int) and _plan_swe != s["total"] else "")
                              if isinstance(_plan_swe, int) and _plan_swe else "")
                say(
                    f"     rozwiązane {s['solved']}/{s['total']} ({s['pct']:.2f}%){_adnot_swe}, "
                    f"testy {s['tests_passed']}/{s['tests_total']} ({s['tests_pct']:.2f}%)" +
                    (f" [nie zmierzono: {', '.join(s['niezmierzone'])}]" if s.get("niezmierzone") else "")
                )
                # Wada #52: pad serwera w części repozytoriów nie może zniknąć
                # po cichu — bez tego wiersza „0/2 (0,00%)” wygląda jak słaby
                # model, a nie jak przerwana infrastruktura.
                if s.get("infra_error_repos"):
                    say(f"     uwaga: {len(s['infra_error_repos'])} repo POMINIĘTE — błąd serwera/modelu "
                        f"({', '.join(s['infra_error_repos'])}); nie wliczone do mianownika")
        except KeyboardInterrupt:
            say("\nPrzerwano przez użytkownika — zapisuję dotychczasowe wyniki.")
            entry["errors"].append("przerwane (KeyboardInterrupt)")
            entry["timings"] = {"total_s": round(time.perf_counter() - t0, 1)}
            results["models"].append(entry)
            break
        except Exception as exc:  # nie zabijaj calego przebiegu z powodu jednego modelu
            entry["errors"].append(f"{type(exc).__name__}: {exc}")
            say(f"  !! błąd: {type(exc).__name__}: {exc}")

        entry["timings"] = {"total_s": round(time.perf_counter() - t0, 1)}
        results["models"].append(entry)

    # ── #86: versioned result schema ──
    # Główny plik wynikowy musi nieść identyfikatory WSZYSTKICH RunSpeców,
    # które weszły w jego skład. Dwa modele w jednym `bench-*.json` to dwa
    # różne RunSpeci (inna tożsamość modelu) — `resume` musi to widzieć.
    from .runspec import SCHEMA_VERSION, spec_ids_from_document
    results["meta"]["schema_version"] = SCHEMA_VERSION
    results["meta"]["run_spec_ids"] = sorted(spec_ids_from_document(results))
    # Kompaktowy odsyłacz (bez 1,5 MB promptów): sam `bench-*.json` mówi,
    # którym zestawem i graderem go zmierzono, nawet po skopiowaniu w inne
    # miejsce bez pliku `runspec-*.json`.
    results["meta"]["run_specs"] = [
        m["quality"]["run_spec_ref"] for m in results["models"]
        if isinstance(m.get("quality"), dict) and isinstance(m["quality"].get("run_spec_ref"), dict)
    ]

    results["meta"]["finished"] = time.strftime("%Y-%m-%d %H:%M:%S")
    results["meta"]["elapsed_s"] = round(time.perf_counter() - _t_start, 1)

    json_path = os.path.join(outdir, f"bench-{stamp}.json")
    md_path = os.path.join(outdir, f"raport-{stamp}.md")
    save_json(results, json_path)
    write_markdown(results, md_path)
    # raport szczegolowy: odpowiedz modelu vs poprawna odpowiedz (per test)
    details_path = os.path.join(outdir, f"szczegoly-{stamp}.md")
    csv_path = os.path.join(outdir, f"szczegoly-{stamp}.csv")
    write_details(results, details_path)
    write_csv(results, csv_path)
    _zapisz_kopie_latest(outdir, results)

    say("\n" + "=" * 78)
    say("PODSUMOWANIE")
    say("=" * 78)
    say(console_summary(results))
    say("")
    say(f"JSON: {json_path}")
    say(f"Raport: {md_path}")
    say(f"Szczegóły (odpowiedzi): {details_path}")
    say(f"CSV: {csv_path}")
    return results
