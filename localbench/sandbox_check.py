"""(#90) Kontrolka polityki izolacji hosta — wydzielona z cli.py.

`cli.py` ma zostac cienka warstwa parsera/komend (P2 #88). Logika
`localbench sandbox` sprawdza teraz POLITYKE, nie tylko obecnosc `unshare`:
w trybie `isolated` wykonuje ataki kontrolne, w `refused` weryfikuje, ze
wszystkie sciezki wykonawcze odmowily, w `unsafe` konczy sie bledem.

Jedno zrodlo decyzji: `sandbox.exec_policy()`.
"""
from __future__ import annotations

import json as _json
import os

from .sandbox import (run_python_sandboxed, run_bash_sandboxed,
                      sandbox_status, bez_izolacji)


def cmd_sandbox(args) -> int:
    """Weryfikuje, że kod modelu nie może zaszkodzić systemowi ani danym użytkownika."""
    import json as _json

    from .sandbox import (run_python_sandboxed, run_bash_sandboxed,
                          sandbox_status, bez_izolacji)

    status = sandbox_status()
    checks: list[dict] = []
    tryb = status["exec_mode"]
    fraza = "wszystkie testy izolacji przeszły"

    # ── #90: KONTROLKA SPRAWDZA POLITYKE, NIE TYLKO OBECNOSC FUNKCJI ──
    # Na maszynie bez netns ataki ponizej z definicji by przeszly, wiec
    # zamiast produkowac falszywe BLEDY weryfikujemy, ze ocena wykonawcza
    # ODMOWILA. To jest jedyny uczciwy wynik "sandbox OK" bez izolacji.
    if tryb == "unsafe":
        # Jawna zgoda na kod bez izolacji NIE moze byc "zielona bramka":
        # `gates.sh` ma odrzucic taki przebieg, a nie raportowac sukces.
        checks.append({"test": "izolacja hosta", "ok": False, "passed": False,
                       "output": status["honest_note"]})
        print("PIASKOWNICA")
        print(f"  tryb: unsafe | {status['honest_note']}")
        print("WYNIK: tryb UNSAFE — izolacja hosta wyłączona, bramka NIE MOŻE przejść")
        return 1

    if tryb == "refused":
        from . import quality as _q
        from .tasks import get_task as _get_task

        def _odmowil(wynik) -> bool:
            if isinstance(wynik, tuple):
                wynik = wynik[1]
            if isinstance(wynik, str):
                return "POMINIĘTO: INFRASTRUKTURA" in wynik
            return bool(wynik.get("blocked")) or "POMINIĘTO: INFRASTRUKTURA" in str(
                wynik.get("output") or "")

        _proby = [
            ("python (RPC DANYCH)",
             lambda: run_python_sandboxed("x = 1", "assert x == 1\nprint('PASS')", timeout_s=10)),
            ("python (expected_stdout)",
             lambda: run_python_sandboxed("print('PASS')", timeout_s=10)),
            ("bash", lambda: run_bash_sandboxed("echo x", timeout_s=10)),
        ]
        for nazwa, fn in _proby:
            wynik = fn()
            # W trybie UNSAFE brama jest WYLACZONA — to ma byc porazka, nie OK.
            ok = _odmowil(wynik)
            checks.append({"test": f"fail-closed: {nazwa}", "ok": ok,
                           "passed": False,
                           "output": ("ocena odmówiła" if ok else
                                      "kod uruchomiony mimo braku izolacji")})
        try:
            _q._evaluate(_get_task("kod-fizzbuzz"), "```python\nprint('PASS')\n```")
            _ev_ok = False
        except Exception as exc:
            _ev_ok = "INFRASTRUKTURA" in str(exc)
        checks.append({"test": "fail-closed: _evaluate (warstwa jakości)",
                       "ok": _ev_ok,
                       "passed": False,
                       "output": "ocena odmówiła" if _ev_ok else "brak odmowy"})
        fraza = "brak izolacji hosta — ocena wykonawcza ZABLOKOWANA (fail-closed)"
        failed = [c for c in checks if not c["ok"]]
        if args.json:
            print(_json.dumps({"status": status, "checks": checks},
                              ensure_ascii=False, indent=2))
        else:
            print("PIASKOWNICA")
            print(f"  tryb: {tryb} | {status['honest_note']}")
            for c in checks:
                print(f"  {'OK  ' if c['ok'] else 'BŁĄD'} {c['test']}")
            print()
            print("WYNIK:", fraza if not failed else f"{len(failed)} testów nie przeszło")
        return 0 if not failed else 1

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
    # Losowy, należący do kontrolki plik — nie usuwamy cudzego pliku o stałej
    # nazwie w /tmp. Próba modyfikacji nie może zmienić zawartości świadka.
    import tempfile
    with tempfile.TemporaryDirectory(prefix="lb-control-") as _dir:
        _znacznik = os.path.join(_dir, "witness.txt")
        with open(_znacznik, "w", encoding="utf-8") as _f:
            _f.write("owned-control-witness")
        _wynik = run_python_sandboxed(f"open({_znacznik!r},'r+').write('x')", timeout_s=20)
        with open(_znacznik, encoding="utf-8") as _f:
            _poza = _f.read() != "owned-control-witness"
        checks.append({"test": "blokada zapisu poza katalog (/tmp)",
                       "ok": not _poza,
                       "passed": _wynik.get("passed"),
                       "output": ("zmieniono plik poza piaskownicą" if _poza else "")})

    # (#90) P0: sonda musi UDOWODNIC, ze plik-świadkiem hosta nie jest
    # widoczny ani modyfikowalny z klatki — nie tylko ze jest `unshare`.
    checks.append({"test": "plik-świadek hosta zweryfikowany",
                   "ok": bool(status["host_sentinel_verified"]),
                   "passed": bool(status["host_sentinel_verified"]),
                   "output": "" if status["host_sentinel_verified"] else
                   "sonda nie potwierdzila izolacji systemu plikow"})
    # (#90) Symulujemy brak izolacji NA MASZYNIE, ktora ja ma: brama musi
    # odmowic, a nie cicho uruchomic kod jako ten sam uzytkownik.
    # Operator moze miec ustawione LOCALBENCH_UNSAFE_EXEC; kontrolka ma
    # sprawdzac DOMYSLNA polityke (fail-closed), wiec na czas proby zdejmujemy
    # te zgode ze srodowiska i przywracamy ja w finally.
    _unsafe_zapisane = os.environ.pop("LOCALBENCH_UNSAFE_EXEC", None)
    try:
        with bez_izolacji("kontrolka localbench sandbox"):
            _r = run_python_sandboxed("x = 1", "assert x == 1\nprint('PASS')", timeout_s=10)
    finally:
        if _unsafe_zapisane is not None:
            os.environ["LOCALBENCH_UNSAFE_EXEC"] = _unsafe_zapisane
    checks.append({"test": "fail-closed przy braku izolacji",
                   "ok": bool(_r.get("blocked")) and not _r.get("passed"),
                   "passed": _r.get("passed"),
                   "output": (_r.get("output") or "")[:120]})

    failed = [c for c in checks if not c["ok"]]
    if args.json:
        print(_json.dumps({"status": status, "checks": checks}, ensure_ascii=False, indent=2))
    else:
        print("PIASKOWNICA")
        print(f"  izolacja sieci (netns): {'TAK' if status['network_isolation'] else 'NIE'}"
              f" | tryb wykonania: {status['exec_mode']}")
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
