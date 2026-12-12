"""Realna kompilacja i uruchomienie kodu C, C++ oraz Javy.

Zasady (takie same jak przy Pythonie):
  * kod modelu wykonuje się w **tymczasowym katalogu**, nie w katalogu użytkownika,
  * twardy timeout kompilacji i uruchomienia,
  * limity pamięci/procesów tylko na POSIX (na Windows `preexec_fn` nie istnieje),
  * brak `dotnet`/`gcc`/`javac` w systemie => uczciwy komunikat, a nie fałszywe 0 pkt.

Kontrakt zadania: program ma wypisać na stdout wynik, a test sprawdza dokładne linie.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import tempfile

from .sandbox import _limits_kwargs  # te same limity co piaskownica Pythona
from .util import truncate

MAX_OUTPUT = 2000


class ToolchainMissing(RuntimeError):
    """Brak kompilatora — to nie jest błąd modelu; wynik nie może być zerem."""


# Narzędzia pobrane przez `tools/Uruchom-Windows.bat` leżą w `tools/<nazwa>`.
# PATH bywa ustawiony dopiero w nowym oknie, a benchmark trzeba dać się uruchomić
# od razu — dlatego szukamy najpierw w PATH, a potem w katalogu projektu.
TOOLS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools")
# względne ścieżki do plików wykonywalnych w katalogach pobranych lokalnie
# Składniki ścieżki jako krotki, NIE napisy z backslashami: na Linuksie (i w testach)
# `"mingw64\\bin\\gcc.exe"` jest jedną nazwą pliku i nigdy nie trafi.
LOKALNE_NARZEDZIA = {
    "gcc": (("mingw64", "bin", "gcc.exe"),),
    "g++": (("mingw64", "bin", "g++.exe"),),
    "node": (("node", "node.exe"),) if os.name == "nt" else (("node", "bin", "node"),),
    "npm": (("node", "npm.cmd"),) if os.name == "nt" else (("node", "bin", "npm"),),
}


def _which(*names: str) -> str | None:
    """Szuka narzędzia w PATH, a potem w `tools/` (pobrane przez skrypt Windows)."""
    for n in names:
        path = shutil.which(n)
        if path:
            return path
        for czesci in LOKALNE_NARZEDZIA.get(n, ()):
            kandydat = os.path.join(TOOLS_DIR, *czesci)
            if os.path.isfile(kandydat) and (n not in ("node", "npm") or os.access(kandydat, os.X_OK)):
                return kandydat
    return None


def java_tools() -> tuple[str | None, str | None]:
    """Zwraca (java, javac); pobrany JDK traktujemy jako nierozłączną parę."""
    exe = ".exe" if os.name == "nt" else ""
    java, javac = (os.path.join(TOOLS_DIR, "jdk", "bin", n + exe) for n in ("java", "javac"))
    if all(os.path.isfile(p) and os.access(p, os.X_OK) for p in (java, javac)):
        return java, javac
    return _which("java"), _which("javac")


def java_runtime_files(java: str | None) -> tuple[str, ...]:
    """Distro JDKs may link their public security policy outside the JDK tree."""
    if not java or os.name != "posix":
        return ()
    home = os.path.dirname(os.path.dirname(os.path.realpath(java)))
    config = os.path.join(home, "conf", "security", "java.security")
    target = os.path.realpath(config)
    # Expose only this public policy file, never its parent configuration tree.
    if re.fullmatch(r"/etc/java-\d+-openjdk/security/java\.security", target) and os.path.isfile(target):
        return (target,)
    return ()


# ── kompilatory C/C++ ────────────────────────────────────────────────────────
# Kolejność ma znaczenie: najpierw kompilator WSPÓLNY dla Windows i Linuksa,
# czyli GCC. Na Linuksie to zwykłe `gcc`/`g++`; na Windowsie **MinGW-w64**, który
# instaluje się pod tymi samymi nazwami (gcc.exe, g++.exe) i przyjmuje te same
# flagi (-O2 -std=c11 -o). Dzięki temu wynik jest porównywalny między systemami
# i nie trzeba dwóch ścieżek w kodzie.
#
# Fallbacki (tylko gdy GCC nie ma):
#   * clang/clang++ — MSYS2, Xcode, LLVM na Windows
#   * MSVC cl.exe   — wymaga INCLUDE/LIB/PATH z vcvarsall, więc wykrywamy go
#                     przez vswhere; sam plik cl.exe w PATH NIE wystarcza
#                     (błąd "cannot open include file 'stdio.h'").
GCC_NAMES = {
    "c": ("gcc", "cc"),
    "cpp": ("g++", "c++"),
}
CLANG_NAMES = {
    "c": ("clang",),
    "cpp": ("clang++",),
}


def _find_msvc() -> dict[str, str] | None:
    """MSVC przez vswhere — cl.exe bez ustawionego środowiska nie skompiluje nic.

    Zwraca ścieżkę do katalogu z cl.exe albo None. Na Linuksie zwraca None od razu.
    """
    if os.name != "nt":
        return None
    vswhere = os.path.join(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"),
                           "Microsoft Visual Studio", "Installer", "vswhere.exe")
    if not os.path.isfile(vswhere):
        return None
    try:
        out = subprocess.run(
            [vswhere, "-latest", "-products", "*", "-requires",
             "Microsoft.VisualStudio.Component.VC.Tools.x86.x64",
             "-property", "installationPath"],
            capture_output=True, text=True, timeout=15,
        ).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return None
    if not out:
        return None
    root = out.splitlines()[0].strip()
    # <VS>\VC\Tools\MSVC\<wersja>\bin\Hostx64\x64\cl.exe
    tools = os.path.join(root, "VC", "Tools", "MSVC")
    if not os.path.isdir(tools):
        return None
    for wersja in sorted(os.listdir(tools), reverse=True):
        for host in ("Hostx64", "Hostx86"):
            for target in ("x64", "x86"):
                cl = os.path.join(tools, wersja, "bin", host, target, "cl.exe")
                if os.path.isfile(cl):
                    return {"path": cl, "vcvars": os.path.join(root, "VC", "Auxiliary", "Build", "vcvars64.bat")}
    return None


def toolchain_status() -> dict[str, dict]:
    """Co jest dostępne w tym systemie (pokazywane przez `doctor`)."""
    status: dict[str, dict] = {}
    for lang in ("c", "cpp"):
        gcc = _which(*GCC_NAMES[lang])
        if gcc:
            status[lang] = {"ok": True, "path": gcc, "flavour": "gcc"}
            continue
        clang = _which(*CLANG_NAMES[lang])
        if clang:
            status[lang] = {"ok": True, "path": clang, "flavour": "clang"}
            continue
        msvc = _find_msvc()
        if msvc:
            status[lang] = {"ok": True, "path": msvc["path"], "flavour": "msvc",
                            "vcvars": msvc["vcvars"]}
            continue
        status[lang] = {"ok": False, "path": None, "flavour": None}
    java, javac = java_tools()
    status["java"] = {"ok": bool(javac and java), "path": javac}
    return status


def _compile_cmd(lang: str, info: dict, exe: str, src: str) -> list[str]:
    """Flagi per kompilator — GCC/clang dzielą składnię, MSVC ma własną.

    Trzymamy to w jednym miejscu, żeby `c` i `cpp` nie rozjechały się przy zmianie.
    """
    flavour = info.get("flavour") or "gcc"
    if flavour == "msvc":
        # cl.exe: /Fe (exe), /EHsc tylko dla C++, /std:c11 /std:c++17
        cmd = [info["path"], "/nologo", "/O2", src, f"/Fe{exe}"]
        cmd += ["/std:c11"] if lang == "c" else ["/std:c++17", "/EHsc"]
        return cmd
    # `-static` (MinGW/Windows) wiąże libstdc++-6.dll, libgcc_s_seh-1.dll i winpthread
    # w plik wykonywalny. Bez tego uruchomienie *skompilowanego* programu kończyło się
    # oknem systemowym „libstdc++-6.dll was not found” / „libgcc_s_seh-1.dll was not
    # found”: pliki leżą w `tools/mingw64/bin`, ale nie ma ich w PATH. Na Linuksie
    # flaga jest nieszkodliwa w typowym użyciu, więc warunkujemy ją systemem.
    cmd = [info["path"], "-O2", "-o", exe, src]
    cmd += ["-std=c11", "-lm"] if lang == "c" else ["-std=c++17"]
    if flavour != "msvc" and (os.name == "nt" or info.get("static", False)):
        cmd.append("-static")
    return cmd


def sprawdz_narzedzia_lokalne() -> dict:
    """Diagnostyka toolchainów pobranych do `tools/` — używane przez `doctor`.

    Najczęstsza pułapka Windows: `gcc.exe` JEST (więc `toolchain_status()` mówi OK),
    ale brakuje bibliotek uruchomieniowych MinGW (`libstdc++-6.dll`,
    `libgcc_s_seh-1.dll`), bo `tools/mingw64/bin` nie ma w PATH. Skutek: systemowe
    okno dialogowe przy KAŻDYM uruchomieniu skompilowanego programu. Tu sprawdzamy
    obie rzeczy naraz i mówimy wprost, czego brakuje.
    """
    raport: dict = {}
    mingw_bin = os.path.join(TOOLS_DIR, "mingw64", "bin")
    raport["mingw_dir"] = mingw_bin if os.path.isdir(mingw_bin) else None
    raport["w_path"] = bool(mingw_bin) and any(
        os.path.normcase(os.path.abspath(p)) == os.path.normcase(os.path.abspath(mingw_bin))
        for p in os.environ.get("PATH", "").split(os.pathsep) if p
    )
    braki: list[str] = []
    raport["listdir_ok"] = True
    if os.path.isdir(mingw_bin):
        try:
            pliki = {f.lower() for f in os.listdir(mingw_bin)}
        except OSError as exc:
            # Windows potrafi odmowic dostepu (WinError 5), gdy katalog jest
            # zablokowany przez antywirus albo inny proces. Nie zgadujemy wtedy
            # brakow — mowimy, ze sprawdzenia nie bylo, i to jest INFORMACJA,
            # a nie ciche "wszystko OK".
            raport["listdir_ok"] = False
            raport["listdir_blad"] = f"{type(exc).__name__}: {exc}"
            pliki = set()
        else:
            for dll in ("libstdc++-6.dll", "libgcc_s_seh-1.dll", "libwinpthread-1.dll"):
                if dll.lower() not in pliki:
                    braki.append(dll)
    raport["brakujace_dll"] = braki
    return raport


def _run_native_impl(lang: str, code: str, stdin_data: str | None = None,
               timeout_s: int = 20, memory_mb: int = 512) -> dict:
    """Kompiluje i uruchamia kod; zwraca {passed, output, stage}."""
    status = toolchain_status()
    if lang in ("c", "cpp") and not status[lang]["ok"]:
        raise ToolchainMissing(f"brak kompilatora {lang} (gcc/g++) w PATH")
    if lang == "java" and not status["java"]["ok"]:
        raise ToolchainMissing("brak javac/java w PATH")

    with tempfile.TemporaryDirectory(prefix="lb-native-") as tmp:
        if lang == "c":
            src = os.path.join(tmp, "answer.c")
            exe = os.path.join(tmp, "answer.exe" if os.name == "nt" else "answer")
            compile_cmd = _compile_cmd("c", status["c"], exe, src)
        elif lang == "cpp":
            src = os.path.join(tmp, "answer.cpp")
            exe = os.path.join(tmp, "answer.exe" if os.name == "nt" else "answer")
            compile_cmd = _compile_cmd("cpp", status["cpp"], exe, src)
        else:  # java
            src = None
            exe = None
            compile_cmd = None  # niżej

        if lang != "java":
            with open(src, "w", encoding="utf-8") as fh:
                fh.write(code)
            comp = _run(compile_cmd, cwd=tmp, timeout_s=max(timeout_s, 60), memory_mb=memory_mb)
            if comp.get("blocked"):
                raise ToolchainMissing(comp["output"])
            if comp["returncode"] != 0:
                return {"passed": False, "stage": "kompilacja",
                        "output": f"KOMPILACJA NIEUDANA ({status[lang].get('flavour', '?')}):\n{comp['output']}"}
            # PATH z katalogiem kompilatora to DRUGA linia obrony po `-static`: gdyby
            # archiwum MinGW nie miało bibliotek statycznych, systemowe DLL-e muszą być
            # znajdowane. Bez tego Windows pokazuje okno dialogowe (modalne!) i benchmark
            # czeka na kliknięcie „OK” zamiast dostać kod błędu.
            run = _run([exe], cwd=tmp, timeout_s=timeout_s, memory_mb=memory_mb,
                       stdin_data=stdin_data,
                       extra_path=os.path.dirname(os.path.abspath(status[lang]["path"])))
            if run.get("blocked"):
                raise ToolchainMissing(run["output"])
            if _brakuje_dll(run["output"]):
                # Windows STATUS_DLL_NOT_FOUND comes from the loader, unlike a
                # missing-library message printed by the submitted program.
                if run["returncode"] & 0xFFFFFFFF == 0xC0000135:
                    raise ToolchainMissing("brak bibliotek uruchomieniowych MinGW: " + run["output"])
            # Wada #64: `returncode` NIE trafiał do wyniku, więc `wynik_ok()`
            # (i każdy inny konsument) nie miał czego sprawdzić — zostawało
            # `passed`. Dla języka z `test_code` to wystarcza, ale przy
            # `wymagaj_passed=False` informacja o kodzie wyjścia ginęła.
            return {"passed": run["returncode"] == 0, "stage": "uruchomienie",
                    "returncode": run["returncode"],
                    "output": run["output"] or "(brak wyjścia)"}

        # Java: klasa publiczna musi być w pliku o jej nazwie
        import re
        m = re.search(r"public\s+(?:final\s+)?class\s+([A-Za-z_$][\w$]*)", code)
        cls = m.group(1) if m else "Main"
        src = os.path.join(tmp, f"{cls}.java")
        with open(src, "w", encoding="utf-8") as fh:
            fh.write(code)
        # JVM rezerwuje dużo pamięci WIRTUALNEJ już przy starcie — RLIMIT_AS 512 MB
        # zabija ją komunikatem "Could not reserve enough space for object heap".
        # Dla Javy polegamy na -Xmx (realny heap) i timeoucie.
        comp = _run([status["java"]["path"], "-J-Xmx256m", "-d", tmp, src],
                    cwd=tmp, timeout_s=max(timeout_s, 60), memory_mb=None)
        if comp.get("blocked"):
            raise ToolchainMissing(comp["output"])
        if comp["returncode"] != 0:
            return {"passed": False, "stage": "kompilacja",
                    "output": f"KOMPILACJA NIEUDANA:\n{comp['output']}"}
        java, _ = java_tools()
        if not java:
            raise ToolchainMissing("brak java")
        run = _run([java, "-XX:+UseSerialGC", "-Xmx256m", "-cp", tmp, cls],
                   cwd=tmp, timeout_s=timeout_s, memory_mb=None, stdin_data=stdin_data)
        if run.get("blocked"):
            raise ToolchainMissing(run["output"])
        return {"passed": run["returncode"] == 0, "stage": "uruchomienie",
                "returncode": run["returncode"],
                "output": run["output"] or "(brak wyjścia)"}


def run_native(lang: str, code: str, stdin_data: str | None = None,
               timeout_s: int = 20, memory_mb: int = 512) -> dict:
    from .sandbox import _stamp_policy
    return _stamp_policy(_run_native_impl(lang, code, stdin_data, timeout_s, memory_mb))


# Komunikaty Windows o brakujących DLL-ach (nasz podproces je przechwytuje, ale
# użytkownik widuje je też jako okna dialogowe, gdy uruchamia plik ręcznie).
# Ślady BŁĘDU w wyjściu programu (wada #63). Rozpoznajemy je w liniach
# NADMIAROWYCH po poprawnym wyniku: program, który wypisał dobry wynik i potem
# się wywalił, nie rozwiązał zadania — a `check_stdout` porównywał tylko
# pierwsze linie. Wzorce celowo wąskie (bez samego słowa „error” gdziekolwiek,
# bo poprawne odpowiedzi mogą je zawierać, np. „error: 0”).
_SLAD_BLEDU = re.compile(
    r"(Traceback \(most recent call last\)|Segmentation fault|core dumped|"
    r"\bMemoryError\b|\bZeroDivisionError\b|\bIndexError\b|\bKeyError\b|"
    r"\bTypeError\b|\bValueError\b|\bNameError\b|\bAssertionError\b|"
    r"\bAttributeError\b|\bRuntimeError\b|terminate called after throwing|"
    r"stack smashing detected|double free or corruption|free\(\): invalid)",
    re.IGNORECASE,
)

_BRAK_DLL_RX = ("libstdc++", "libgcc_s", "libwinpthread", "was not found",
                "nie można znaleźć", "cannot be found", "0xc0000135")


def _brakuje_dll(output: str) -> str:
    """Zwraca nazwę brakującej biblioteki albo pusty napis.

    Rozpoznaje oba warianty: komunikat konsolowy MinGW i błąd systemowy Windows
    (`The code execution cannot proceed because libstdc++-6.dll was not found`).
    """
    import re as _re

    low = (output or "").lower()
    if not any(k.lower() in low for k in _BRAK_DLL_RX):
        return ""
    m = _re.search(r"([\w.+-]*lib(?:stdc\+\+|gcc_s[\w-]*|winpthread[\w-]*)[\w.+-]*\.dll)", output, _re.I)
    return m.group(1) if m else "brakująca biblioteka DLL"


def _run(cmd: list[str], cwd: str, timeout_s: int, memory_mb: int | None,
         stdin_data: str | None = None, extra_path: str | None = None) -> dict:
    # (#90) Jedna polityka: kompilacja/uruchomienie kodu kandydata tylko
    # pod zweryfikowana izolacja hosta (ocena zewnetrzna, P0 #2).
    from .sandbox import require_host_isolation as _wymagaj
    _odmowa = _wymagaj()
    if _odmowa:
        return {"returncode": -1, "output": _odmowa["output"],
                "blocked": True, "isolated": False, "safe": False}
    from .sandbox import _clean_env, _stamp_policy, worker_run
    from .isolated_worker import WorkerUnavailable
    env = _clean_env({"PATH": os.environ.get("PATH", ""),
                      "PYTHONIOENCODING": "utf-8"})
    if extra_path and os.path.isdir(extra_path):
        env["PATH"] = extra_path + os.pathsep + env.get("PATH", "")
    readonly = []
    for candidate in (extra_path, cmd[0] if cmd else None) if os.name == "posix" else ():
        if candidate and os.path.isabs(candidate) and os.path.exists(candidate):
            path = os.path.realpath(candidate)
            java = os.path.basename(path) in ("java", "javac")
            if java:
                readonly.extend(java_runtime_files(path))
            path = path if os.path.isdir(path) else os.path.dirname(path)
            if java and os.path.basename(path) == "bin" and path != "/usr/bin":
                path = os.path.dirname(path)  # JVM potrzebuje też lib/, conf/ i modules
            if os.path.commonpath((path, os.path.realpath(cwd))) != os.path.realpath(cwd):
                readonly.append(path)
    limits = _limits_kwargs(memory_mb) if memory_mb else {}
    try:
        proc = worker_run(cmd, cwd=cwd, timeout=timeout_s, env=env,
                          readonly=readonly, input=stdin_data, **limits)
    except subprocess.TimeoutExpired:
        return _stamp_policy({"returncode": -1, "output": f"TIMEOUT po {timeout_s}s", "safe": True})
    except (WorkerUnavailable, OSError) as exc:
        return _stamp_policy({"returncode": -1, "output": f"POMINIĘTO: INFRASTRUKTURA: {exc}",
                              "blocked": True, "isolated": False, "safe": False})
    out = ((proc.stdout or "") + (proc.stderr or "")).strip()
    return _stamp_policy({"returncode": proc.returncode, "output": truncate(out, MAX_OUTPUT),
                          "safe": True})


def wynik_ok(result: dict) -> bool:
    """Czy program w ogóle się WYKONAŁ (nie: „czy test wypisał PASS”).

    `passed` w wyniku piaskownicy znaczy „w teście było PASS”, a nie „brak błędu”,
    więc przy `wymagaj_passed=False` trzeba sprawdzić osobno: kod wyjścia 0
    i brak śladu błędu uruchomienia/timeoutu w wyjściu.
    """
    if result.get("passed"):
        return True
    out = str(result.get("output") or "")
    if "TIMEOUT" in out or "blad uruchomienia" in out or "błąd uruchomienia" in out:
        return False
    rc = result.get("returncode")
    return rc == 0


def check_stdout(result: dict, expected_lines: list[str],
                 wymagaj_passed: bool = True, *, unordered: bool = False,
                 exact_lines: bool = False) -> tuple[bool, str]:
    """Czy program wypisał dokładnie oczekiwane linie (z tolerancją białych znaków).

    `wymagaj_passed=False` dla piaskownicy Pythona: tam `passed` znaczy „w teście
    było PASS”, a nie „program się wykonał bez błędu”. Zadania z `expected_stdout`
    nie mają testu, więc wykonanie sprawdzamy osobno.
    """
    if wymagaj_passed and not result.get("passed"):
        return False, result.get("output", "")[:600]
    # Wada #64: w ścieżce natywnej `wymagaj_passed=False`, więc `passed` (a więc
    # i kod wyjścia) było IGNOROWANE. Program, który wypisał poprawny wynik
    # i padł na SIGSEGV (`returncode = -11`), dostawał PASS — bo wyjście
    # wyglądało dobrze, a sygnał nie trafiał do porównania. Dodatkowo wyjście
    # pustego programu to tekst „(brak wyjścia)”, który udawał treść.
    if not wynik_ok(result):
        return False, f"program zakończył się błędem (kod {result.get('returncode')!r}): " \
                      f"{result.get('output', '')!r:.300}"
    from .util import line_matches

    output = result.get("stdout", result.get("output")) if exact_lines else result.get("output")
    got = [ln.strip() for ln in (output or "").splitlines() if exact_lines or ln.strip()]
    want = [ln.strip() for ln in expected_lines if ln.strip()]
    if exact_lines and len(got) != len(want):
        return False, f"oczekiwano {len(want)} linii, otrzymano {len(got)}"
    # Wada #51: przy PUSTEJ liście oczekiwań `all(...)` po pustym `zip` jest
    # prawdziwe, więc `check_stdout({"passed": False, "output": "Segmentation fault"}, [])`
    # zwracało (True, "PASS") — zadanie dostawało pełny punkt za program, który
    # się wywalił. `wymagaj_passed=False` (piaskownica Pythona) nie sprawdza
    # `passed`, więc nic tego nie łapało. Puste oczekiwania = nie ma czego
    # porównać: liczy się WYŁĄCZNIE to, że program wykonał się bez błędu.
    if not want:
        if wynik_ok(result):
            return True, "PASS (program wykonał się; brak oczekiwanych linii)"
        return False, (result.get("output") or "(program zakończył się błędem)")[:600]
    if unordered:
        # Dopasowanie dwudzielne zachowuje wielokrotność i tolerancję line_matches;
        # nie zakłada, że relacja tolerancji jest porządkiem do sortowania.
        if len(got) != len(want) or any(_SLAD_BLEDU.search(line) for line in got):
            return False, f"oczekiwano dokładnie {want}, otrzymano {got}"
        matched: dict[int, int] = {}
        def assign(i: int, seen: set[int]) -> bool:
            for j, expected in enumerate(want):
                if j in seen or not line_matches(got[i], expected):
                    continue
                seen.add(j)
                if j not in matched or assign(matched[j], seen):
                    matched[j] = i
                    return True
            return False
        if all(assign(i, set()) for i in range(len(got))):
            return True, "PASS"
        return False, f"oczekiwano {want} w dowolnej kolejności, otrzymano {got}"
    # porównujemy linia-po-linii z pominięciem diakrytyków i kodowania konsoli:
    # „C++ działa” zalicza zadanie, które oczekuje „C++ dziala” (karałoby za polszczyznę)
    # Wada #63: `len(got) >= len(want)` przepuszczało DOWOLNY nadmiar. Program,
    # który wypisał poprawny wynik, a potem `Traceback` albo `Segmentation fault`,
    # dostawał PASS — bo porównywane były tylko pierwsze linie. Wystarczyło, że
    # wynik był poprawny PRZED błędem.
    #
    # Porównujemy więc dokładnie tyle linii, ile oczekujemy, ale nadmiar musi być
    # PUSTY albo być diagnostyką (ostrzeżenie), a nie śladem błędu. Ślad błędu
    # (`Traceback`, `Error`, `Exception`, `core dumped`, `segmentation fault`)
    # unieważnia wynik, nawet gdy liczby się zgadzają.
    if len(got) >= len(want) and all(line_matches(g, w) for g, w in zip(got, want)):
        nadmiar = got[len(want):]
        if not nadmiar:
            return True, "PASS"
        if any(_SLAD_BLEDU.search(ln) for ln in nadmiar):
            return False, f"wynik poprawny, ale program zgłosił błąd: {nadmiar[:3]}"
        # Dodatkowe linie diagnostyczne (np. „debug: x=5”) nie są wynikiem, ale
        # też nie dowodzą błędu — zgłaszamy PASS z jawną informacją, żeby
        # w raporcie było widać, że wyjście nie było dokładnie takie.
        return True, f"PASS (nadmiarowe linie: {nadmiar[:3]})"
    return False, f"oczekiwano {want}, otrzymano {got[:len(want)] or got}"
