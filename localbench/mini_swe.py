"""mini-SWE: lokalny, uproszczony odpowiednik SWE-bench / DeepSWE.

Agent dostaje repozytorium z bledem i budzet krokow. Ma narzedzia: lista plikow, czytanie,
zapis, dopisanie, uruchamianie polecen w sandboxie, zakonczenie. Ocena: ukryte testy pytest
doklejane do KOPII katalogu po zakonczeniu pracy - agent nie widzi ich ani nie moze zmienic.
"""
from __future__ import annotations

import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass, field

from .client import LLMClient, LLMError
from .config import ModelConfig, Settings
from .mini_repos import MiniRepo, get_repos
from .pokrycie import BAZA_PLAN, stan_pokrycia
from .util import extract_code, first_json, safe_join, truncate

SYSTEM_PROMPT = """Jesteś agentem programistycznym pracującym w repozytorium. Twoim zadaniem jest \
naprawić błąd opisany w zgłoszeniu (issue) tak, aby przeszły ukryte testy.

ZASADY
- Modyfikuj wyłącznie pliki źródłowe repozytorium. Nie twórz plików testów - są ukryte i niedostępne.
- Nie zgaduj: najpierw przeczytaj odpowiednie pliki, potem je poprawiaj.
- Masz ograniczoną liczbę kroków, więc działaj konkretnie.
- W każdym kroku wykonaj JEDNĄ akcję i poczekaj na jej wynik.

NARZĘDZIA (odpowiadaj blokiem akcji, bez zbędnego komentarza)
1) Lista plików:
```action
{"action": "list_files"}
```
2) Czytanie pliku:
```action
{"action": "read_file", "path": "shopkit/text.py"}
```
3) Zapis całego pliku (podaj CAŁĄ nową treść pliku):
```write_file path="shopkit/text.py"
<pełna nowa treść pliku>
```
albo równoważnie:
```action
{"action": "write_file", "path": "shopkit/text.py", "content": "pełna treść z \\n w JSON"}
```
4) Dopisanie na końcu pliku (wygodne przy tworzeniu nowego pliku):
```append_file path="shopkit/extra.py"
<treść do dopisania>
```
5) Uruchomienie polecenia sprawdzającego (dozwolone: python, python3, pytest, ls, cat, grep, find):
```action
{"action": "run", "command": "python -c \\"from shopkit.text import slugify; print(slugify('Test!'))\\""}
```
6) Zakończenie pracy:
```action
{"action": "finish", "summary": "co zostało poprawione"}
```

Po każdej akcji dostaniesz wynik. Nie powtarzaj tej samej akcji, jeśli jej wynik już znasz.
"""


# --------------------------------------------------------------------- sandbox
class Sandbox:
    def __init__(self, repo: MiniRepo):
        self.repo = repo
        self.root = tempfile.mkdtemp(prefix=f"miniswe-{repo.name}-")
        for rel, content in repo.files.items():
            path = safe_join(self.root, rel)
            os.makedirs(os.path.dirname(path) or self.root, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(content)

    def cleanup(self) -> None:
        shutil.rmtree(self.root, ignore_errors=True)

    # -- narzedzia
    def list_files(self) -> str:
        out = []
        for dirpath, dirnames, filenames in os.walk(self.root):
            dirnames[:] = [d for d in dirnames if d not in (".git", "__pycache__", ".pytest_cache")]
            for name in sorted(filenames):
                rel = os.path.relpath(os.path.join(dirpath, name), self.root)
                out.append(rel)
        return "\n".join(sorted(out)) or "(pusty katalog)"

    def read_file(self, path: str) -> str:
        target = safe_join(self.root, path)
        if not os.path.isfile(target):
            return f"BŁĄD: plik {path} nie istnieje. Dostępne pliki:\n{self.list_files()}"
        with open(target, "r", encoding="utf-8", errors="replace") as fh:
            return truncate(fh.read(), 12000)

    def write_file(self, path: str, content: str) -> str:
        if not (path or "").strip():
            return "BŁĄD: brak ścieżki pliku."
        target = safe_join(self.root, path)
        os.makedirs(os.path.dirname(target) or self.root, exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(content if content is not None else "")
        return f"OK: zapisano {path} ({len(content or '')} znaków)."

    def append_file(self, path: str, content: str) -> str:
        target = safe_join(self.root, path)
        os.makedirs(os.path.dirname(target) or self.root, exist_ok=True)
        with open(target, "a", encoding="utf-8") as fh:
            fh.write(content or "")
        return f"OK: dopisano {len(content or '')} znaków do {path}."

    ALLOWED_CMDS = {"python", "python3", "pytest", "ls", "cat", "grep", "find", "py.test"}

    # Polecenia, które agent może uruchomić. `python -c "…"` jest w praktyce
    # dowolnym kodem, więc sam allowlist nie chroni przed niczym, co wynika
    # z treści polecenia — musi je ograniczać środowisko, tak jak w ocenie.
    def _env(self) -> dict:
        """Czyste środowisko agenta — bez sekretów harnessu (wada #53).

        Zmierzone (przed naprawą): `Sandbox.run("python -c …")` dostawał
        `{**os.environ, PYTHONDONTWRITEBYTECODE}`, więc agent widział
        `OPENAI_API_KEY` procesu uruchamiającego benchmark (a wraz z nim
        PYTHONPATH, proxy, hasła w zmiennych). Wystarczyło, że model poprosi
        o `import os; print(os.environ)`, a sekret trafiał do odpowiedzi i do
        pliku wyników. Piaskownica oceny (`sandbox._clean_env`) od dawna tego
        nie robi — mini-SWE było jedynym miejscem z pełnym `os.environ`.
        """
        from .sandbox import _clean_env

        env = _clean_env({"PYTHONDONTWRITEBYTECODE": "1"})
        # PATH z `_clean_env` nie zawiera katalogu interpretera (np. /usr/local/bin),
        # w którym często stoi `pytest` — dopisujemy TYLKO katalogi z `sys.executable`.
        env["PATH"] = os.path.dirname(os.path.abspath(sys.executable)) + os.pathsep + env["PATH"]
        return env

    def run(self, command: str) -> str:
        # Bezpośrednie wywołanie akcji agenta nie może ominąć bramy oceny.
        from .sandbox import require_host_isolation
        odmowa = require_host_isolation()
        if odmowa:
            return odmowa["output"]
        try:
            parts = shlex.split(command or "")
        except ValueError as exc:
            return f"BŁĄD składni polecenia: {exc}"
        if not parts:
            return "BŁĄD: puste polecenie."
        if os.path.basename(parts[0]) not in self.ALLOWED_CMDS:
            return f"BŁĄD: niedozwolone polecenie {parts[0]!r}. Dozwolone: {sorted(self.ALLOWED_CMDS)}"
        # `TMPDIR` na katalog zadania: kod agenta nie pisał do prawdziwego /tmp
        # (ta sama klasa wycieku co #44/#45, tu przez podproces).
        with tempfile.TemporaryDirectory(prefix="miniswe-run-") as tmp:
            try:
                env = self._env()
                env["TMPDIR"] = tmp
                from .sandbox import worker_run, exec_policy
                proc = worker_run(parts, cwd=self.root, timeout=60, env=env)
                out = (proc.stdout or "") + (proc.stderr or "")
                note = "UNSAFE (safe=False)\n" if exec_policy()["unsafe"] else ""
                return truncate(f"{note}exit={proc.returncode}\n{out.strip()}", 3000)
            except subprocess.TimeoutExpired:
                return "BŁĄD: polecenie przekroczyło limit 60 s."
            except Exception as exc:
                return f"BŁĄD uruchomienia: {exc}"


# --------------------------------------------------------------------- parsowanie
def parse_actions(text: str) -> list[dict]:
    """Wyciaga akcje z odpowiedzi modelu: bloki ```write_file path=..., ```append_file, ```action (JSON)."""
    actions: list[dict] = []
    if not text:
        return actions

    # 1) bloki zapisu: ```write_file path="x" \n tresc \n```
    pattern = re.compile(r"```(write_file|append_file)\s+path\s*=\s*[\"']?([^\"'\n]+)[\"']?\s*\n(.*?)```", re.S)
    consumed_spans: list[tuple[int, int]] = []
    for m in pattern.finditer(text):
        kind, path, body = m.group(1), m.group(2).strip(), m.group(3)
        actions.append((m.start(), {"action": kind, "path": path, "content": body}))
        consumed_spans.append((m.start(), m.end()))

    # 2) bloki ```action / ```json z obiektem
    for m in re.finditer(r"```(?:action|json|tool)?\s*\n?(.*?)```", text, re.S):
        if any(s <= m.start() < e for s, e in consumed_spans):
            continue
        blob = m.group(1)
        obj = first_json(blob)
        if isinstance(obj, dict) and obj.get("action"):
            actions.append((m.start(), obj))

    # 3) odpowiedzi bez ogrodzen: pierwszy obiekt JSON z "action"
    if not actions:
        obj = first_json(text)
        if isinstance(obj, dict) and obj.get("action"):
            actions.append((len(text), obj))

    actions.sort(key=lambda pair: pair[0])
    cleaned: list[dict] = []
    for _, act in actions:
        name = str(act.get("action", "")).strip().lower().replace("-", "_")
        act["action"] = name
        cleaned.append(act)
    return cleaned


def _trim_messages(messages: list[dict], keep_tail: int = 14) -> list[dict]:
    """Chroni przed przekroczeniem -c serwera: zostawia poczatek (system + issue) i ostatnie kroki."""
    if len(messages) <= keep_tail + 2:
        return messages
    head = messages[:2]
    tail = messages[-keep_tail:]
    return head + [{"role": "user", "content": "(wcześniejsze kroki pominięte, aby zmieścić się w kontekście)"}] + tail


def _action_signature(act: dict) -> str:
    return json.dumps(
        {k: (v if k != "content" else len(v or "")) for k, v in act.items() if k != "content"},
        sort_keys=True,
        ensure_ascii=False,
    )


# --------------------------------------------------------------------- ocena
def _env_oceny() -> dict:
    """Czyste środowisko UKRYTYCH TESTÓW (wada #60).

    Zmierzone: kod agenta, importowany przez ukryty test, dostawał PEŁNE
    `os.environ` procesu benchmarku — czyli sekrety wyciekały nie tylko na
    etapie pracy agenta (#53), ale i na etapie OCENY. Agent nie musi nawet
    nic wypisywać: wystarczy, że jego kod zapisze `os.environ` do pliku, który
    potem przeczyta (albo że test niechcący importuje moduł agenta).

    Środowisko jak w ocenie zadań (`sandbox._clean_env`), plus:
      * katalog interpretera w `PATH`, żeby `pytest` się znalazł,
      * `PYTHONDONTWRITEBYTECODE` (bez .pyc w katalogu oceny).
    """
    from .sandbox import _clean_env

    env = _clean_env({"PYTHONDONTWRITEBYTECODE": "1"})
    env["PATH"] = os.path.dirname(os.path.abspath(sys.executable)) + os.pathsep + env["PATH"]
    return env


def grade_repo(sandbox_root: str, repo: MiniRepo, timeout_s: int = 120) -> dict:
    # (#90) Ocena P0: grade_repo wola `python -m pytest` w katalogu, ktory
    # kontrolowal agent. Bez zweryfikowanej izolacji hosta NIE wolno go
    # uruchomic — inaczej kandydat czyta/zmienia pliki uzytkownika.
    from .sandbox import require_host_isolation as _wymagaj, _stamp_policy
    from .isolated_worker import WorkerUnavailable
    _odmowa = _wymagaj()
    if _odmowa:
        return {"passed": False, "tests_passed": 0, "tests_failed": 0,
                "tests_total": 0, "zmierzone": False,
                "output": _odmowa["output"][:2500], "grade_wall_s": 0.0,
                "blocked": True, "isolated": False, "safe": False}
    eval_root = tempfile.mkdtemp(prefix=f"miniswe-eval-{repo.name}-")
    try:
        # kopia pracy agenta bez plikow testowych, ktore sam utworzyl
        for dirpath, dirnames, filenames in os.walk(sandbox_root):
            dirnames[:] = [d for d in dirnames
                           if d not in ("__pycache__", ".pytest_cache", ".git")
                           and not os.path.islink(os.path.join(dirpath, d))]
            for name in filenames:
                src = os.path.join(dirpath, name)
                # Kopiowanie symlinku przez rodzica mogłoby ujawnić plik
                # hosta, choć proces kandydata nie miał do niego dostępu.
                if os.path.islink(src):
                    continue
                rel = os.path.relpath(src, sandbox_root)
                if re.match(r"(^|.*/)(test_.*\.py|.*_test\.py|conftest\.py)$", rel.replace("\\", "/")):
                    continue
                dst = os.path.join(eval_root, rel)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copy2(src, dst)

        hidden_tests = []
        for rel, content in repo.grade.items():
            path = safe_join(eval_root, rel)
            os.makedirs(os.path.dirname(path) or eval_root, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(content)
            hidden_tests.append(rel)

        started = time.perf_counter()
        try:
            from .sandbox import worker_run
            proc = worker_run(
                # ── WADA #70: agent mógł PODSZYĆ się pod pytest ──
                # `python -m pytest` szuka modułu `pytest` NAJPIERW w cwd, a cwd to
                # katalog z kodem agenta (kopia jego pracy). Zmierzone: dodanie pliku
                # `pytest.py` zawierającego samo `print('1 passed')` dawało
                # `passed=True, tests_passed=1` — a UKRYTE testy nie uruchomiły się
                # wcale. Agent nie musiał naprawić ani jednej linii.
                # `-I` (izolacja) usuwa cwd z `sys.path`, więc `-m pytest` znajduje
                # PRAWDZIWY pytest z instalacji, a nie plik agenta.
                [sys.executable, "-I", "-m", "pytest", "-q", "--no-header",
                 "-p", "no:cacheprovider"] + hidden_tests,
                cwd=eval_root,
                capture_output=True,
                text=True,
                timeout=timeout_s,
                env=_env_oceny(),
            )
            output = ((proc.stdout or "") + (proc.stderr or "")).strip()
            passed = proc.returncode == 0
        except subprocess.TimeoutExpired:
            output = f"TIMEOUT testow po {timeout_s}s"
            passed = False
        except (OSError, WorkerUnavailable) as exc:
            return {"passed": False, "tests_passed": 0, "tests_failed": 0,
                    "tests_total": 0, "zmierzone": False, "blocked": True,
                    "safe": False, "isolated": False,
                    "output": f"POMINIĘTO: INFRASTRUKTURA: {exc}", "grade_wall_s": 0.0}

        summary = _parse_pytest_counts(output)
        return _stamp_policy({
            "passed": passed, "safe": True,
            "tests_passed": summary["passed"],
            "tests_failed": summary["failed"],
            "tests_total": summary["passed"] + summary["failed"],
            # `zmierzone=False` = testy się NIE URUCHOMIŁY (np. agent zepsuł import,
            # więc pytest nie mógł zebrać plików). Wtedy 0/0 znaczy „nie zmierzono”,
            # a nie „model nic nie zrobił” — raport musi to rozróżnić.
            "zmierzone": summary["zmierzone"],
            "output": truncate(output, 2500),
            "grade_wall_s": round(time.perf_counter() - started, 2),
        })
    finally:
        shutil.rmtree(eval_root, ignore_errors=True)


def _parse_pytest_counts(output: str) -> dict:
    """Liczby z podsumowania pytest: passed / failed / errors.

    Wada #43 (zmierzona): brano tylko JEDNO wystąpienie `failed|error`.
    Gdy agent zepsuł import w module, pytest **nie zbiera testów** i mówi
    `no tests ran in 0.00s` — wtedy wynik był `0/0`, a raport pokazywał
    „testy 0/0 (0,00%)”, czyli „zmierzono zero testów” zamiast „zadanie
    niespełnione”. Przy mieszanym podsumowaniu (`2 failed, 1 error`) licznik
    też gubił drugi typ porażki.

    Teraz zliczamy KAŻDY typ osobno (pytest wypisuje je w jednej linii,
    po przecinkach) i pamiętamy, czy podsumowanie w ogóle się pojawiło —
    brak podsumowania to `zmierzone: False`, a nie „zero testów”.
    """
    passed = failed = errors = 0
    for m in re.finditer(r"(\d+) passed", output):
        passed = max(passed, int(m.group(1)))
    for m in re.finditer(r"(\d+) failed", output):
        failed = max(failed, int(m.group(1)))
    for m in re.finditer(r"(\d+) errors?", output):
        errors = max(errors, int(m.group(1)))
    podsumowanie = bool(re.search(r"\d+ (?:passed|failed|errors?|skipped)|no tests ran", output))
    return {"passed": passed, "failed": failed + errors, "errors": errors,
            "zmierzone": podsumowanie and (passed + failed + errors) > 0}


# --------------------------------------------------------------------- pętla agenta
@dataclass
class StepLog:
    step: int
    actions: list[dict] = field(default_factory=list)
    results: list[str] = field(default_factory=list)
    tokens_out: int | None = None
    wall_s: float = 0.0


class InfraError(LLMError):
    """Błąd INFRASTRUKTURY w mini-SWE — nie wolno go liczyć jako porażki modelu.

    Wada #52: `run_repo` łapał `LLMError` (pad serwera, timeout, przerwany
    strumień) i zwracał `passed=False` z `grade` z PUSTEGO repozytorium —
    `zmierzone=True`, 4/6 testów, „nie rozwiązane”. `run_swe` sumował to do
    mianownika, więc model dostawał 0% za to, że serwer padł. Ten sam błąd,
    który w warstwie jakości od dawna jest wyłączony z mianownika (#16–#25).
    """


def run_repo(
    client: LLMClient,
    model: ModelConfig,
    repo: MiniRepo,
    settings: Settings,
    max_steps: int | None = None,
    verbose: bool = False,
) -> dict:
    steps_budget = max_steps or settings.swe_budget_steps
    from .sandbox import require_host_isolation
    odmowa = require_host_isolation()
    if odmowa:
        return {"repo": repo.name, "passed": False, "finished": False,
                "finish_summary": "", "steps_used": 0, "steps_budget": steps_budget,
                "tokens_out": 0, "wall_s": 0.0,
                "grade": {"passed": False, "tests_passed": 0, "tests_failed": 0,
                          "tests_total": 0, "zmierzone": False, "blocked": True,
                          "safe": False, "isolated": False,
                          "output": odmowa["output"], "grade_wall_s": 0.0},
                "error": odmowa["output"], "error_infra": True, "trace": []}
    sandbox = Sandbox(repo)
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {
            "role": "user",
            "content": (
                f"Zgłoszenie do naprawy w repozytorium `{repo.name}`:\n\n{repo.issue}\n\n"
                f"Struktura na start:\n{sandbox.list_files()}\n\n"
                f"{repo.entry_hint}\n\nZacznij od przeczytania plików, które trzeba zmienić."
            ),
        },
    ]
    log: list[StepLog] = []
    finished = False
    finish_summary = ""
    error: str | None = None
    token_total = 0
    wall_total = 0.0
    repeated = 0

    try:
        for step in range(1, steps_budget + 1):
            messages = _trim_messages(messages)
            try:
                resp = client.chat(
                    model.served_model_name,
                    messages,
                    max_tokens=1600,
                    temperature=settings.temperature,
                    seed=settings.seed,
                    stream=True,
                )
            except LLMError as exc:
                error = f"błąd modelu w kroku {step}: {exc}"
                break

            wall_total += resp.wall_s
            token_total += resp.out_tokens or 0
            actions = parse_actions(resp.text)
            step_log = StepLog(step=step, actions=actions, tokens_out=resp.out_tokens, wall_s=round(resp.wall_s, 2))

            if not actions:
                hint = (
                    "Nie rozpoznałem żadnej akcji. Odpowiedz WYŁĄCZNIE blokiem akcji, np.\n"
                    "```action\n{\"action\": \"read_file\", \"path\": \"...\"}\n```\n"
                    "albo użyj bloku ```write_file path=\"...\" z pełną treścią pliku."
                )
                messages.append({"role": "assistant", "content": resp.text or ""})
                messages.append({"role": "user", "content": hint})
                step_log.results.append("(brak akcji)")
                log.append(step_log)
                continue

            for act in actions:
                name = act.get("action")
                if name == "finish":
                    finished = True
                    finish_summary = str(act.get("summary") or "")
                    step_log.results.append("finish")
                    break
                try:
                    if name == "list_files":
                        result = sandbox.list_files()
                    elif name == "read_file":
                        result = sandbox.read_file(str(act.get("path") or ""))
                    elif name == "write_file":
                        result = sandbox.write_file(str(act.get("path") or ""), str(act.get("content") or ""))
                    elif name == "append_file":
                        result = sandbox.append_file(str(act.get("path") or ""), str(act.get("content") or ""))
                    elif name == "run":
                        result = sandbox.run(str(act.get("command") or ""))
                    else:
                        result = (
                            f"BŁĄD: nieznana akcja {name!r}. Dostępne: list_files, read_file, write_file, "
                            "append_file, run, finish."
                        )
                except ValueError as exc:  # path traversal, pusta sciezka
                    result = f"BŁĄD: {exc}"
                step_log.results.append(result[:1500])

            log.append(step_log)
            if finished:
                break

            # sprzezenie zwrotne: wynik ostatnich akcji
            feedback = "\n\n".join(f"WYNIK {i + 1}:\n{r}" for i, r in enumerate(step_log.results))
            messages.append({"role": "assistant", "content": resp.text or ""})
            notes = ""
            sigs = [_action_signature(a) for a in actions]
            if sigs and all(s == sigs[0] for s in sigs) and len(log) > 2:
                last_ok = log[-2].actions and [_action_signature(a) for a in log[-2].actions] == sigs
                if last_ok:
                    repeated += 1
                    notes = "\n\nUWAGA: powtarzasz tę samą akcję trzeci raz. Zmień podejście albo zakończ pracę akcją finish."
            messages.append({"role": "user", "content": f"{feedback}{notes}"})
            if verbose:
                print(f"    krok {step}/{steps_budget}: {[a.get('action') for a in actions]}")

            # Wada #55: po OSTATNIM kroku budżetu pętla kończyła się bez słowa.
            # Agent wykonał akcje (np. `write_file`) i nie dostał ani wyniku,
            # ani szansy na `finish` — a w wyniku (`finished=False`) wyglądało
            # to, jakby sam się poddał. Teraz dostaje jawny komunikat o wyczerpaniu
            # budżetu, który trafia też do `trace` (widoczny w raporcie).
            if step == steps_budget:
                step_log.results.append(
                    f"BUDŻET WYCZERPANY: to był ostatni z {steps_budget} kroków — "
                    f"zmiany w plikach zostają, ale akcja `finish` nie zostanie już wykonana.")
                if verbose:
                    print(f"    krok {step}/{steps_budget}: budżet wyczerpany")

        # Wada #52: PRZY BŁĘDZIE NIE MA CZEGO OCENIAĆ. Wcześniej `grade_repo`
        # uruchamiał się zawsze — po padzie serwera w kroku 1 oceniano PUSTE
        # repozytorium (4/6 testów przechodzi, bo testy nie dotyczą braków)
        # i wynik wyglądał jak „model nic nie naprawił”. Teraz błąd modelu/serwera
        # daje `zmierzone=False` + `error_infra`, a `run_swe` wyrzuca go z mianownika.
        if error:
            grade = {
                "passed": False, "tests_passed": 0, "tests_failed": 0, "tests_total": 0,
                "zmierzone": False, "output": f"nie oceniano — {error}",
                "grade_wall_s": 0.0,
            }
        else:
            grade = grade_repo(sandbox.root, repo, timeout_s=settings.swe_test_timeout_s)
    except Exception as exc:      # noqa: BLE001 — wada #61, patrz komentarz niżej
        # Wada #61: pętla łapała WYŁĄCZNIE `LLMError`. Każdy inny wyjątek
        # (np. `ValueError` z parsowania JSON-a w kliencie, `KeyError` na
        # nieoczekiwanym kształcie odpowiedzi) przerywał CAŁY przebieg
        # mini-SWE i leciał do `run_swe` — jedno repozytorium z 3 wywalało
        # wynik wszystkich, a ranking dostawał zero punktów jak za słaby model.
        # Dodatkowo `grade` było przypisane tylko w dwóch gałęziach, więc
        # każda inna ścieżka kończyła się `NameError: grade`.
        #
        # Traktujemy to jak błąd INFRASTRUKTURY (nie modelu): `zmierzone=False`,
        # `error_infra=True`, więc repo wypada z mianownika — ale wynik
        # przebiegu powstaje i widać w nim, co się stało.
        error = f"nieoczekiwany błąd w kroku {len(log) + 1}: {type(exc).__name__}: {exc}"
        grade = {
            "passed": False, "tests_passed": 0, "tests_failed": 0, "tests_total": 0,
            "zmierzone": False, "output": f"nie oceniano — {error}",
            "grade_wall_s": 0.0,
        }
    finally:
        sandbox.cleanup()

    return {
        "repo": repo.name,
        "passed": grade["passed"],
        "finished": finished,
        "finish_summary": finish_summary,
        "steps_used": len(log),
        "steps_budget": steps_budget,
        "tokens_out": token_total,
        "wall_s": round(wall_total, 1),
        "grade": grade,
        "error": error or (grade.get("output") if grade.get("blocked") else None),
        # `error_infra` = błąd MODELU/SERWERA (timeout, pad połączenia, przerwany
        # strumień). Tylko to wyłączamy z mianownika. Błąd samego agenta (np.
        # `ocenił się na 0`) to nadal porażka modelu i liczy się normalnie.
        "error_infra": bool(error or grade.get("blocked")),
        "trace": [
            {
                "step": s.step,
                "actions": [{k: v for k, v in a.items() if k != "content"} | {"content_chars": len(a.get("content") or "")} for a in s.actions],
                "results": s.results,
                "tokens_out": s.tokens_out,
                "wall_s": s.wall_s,
            }
            for s in log
        ],
    }


def run_swe(
    client: LLMClient,
    model: ModelConfig,
    settings: Settings,
    repos: list[str] | None = None,
    max_steps: int | None = None,
    verbose: bool = False,
) -> dict:
    picked = get_repos(repos)
    results = []
    for repo in picked:
        if verbose:
            print(f"    repo: {repo.name} (budżet {max_steps or settings.swe_budget_steps} kroków)")
        try:
            results.append(run_repo(client, model, repo, settings, max_steps=max_steps, verbose=verbose))
        except Exception as exc:      # noqa: BLE001 — wada #61
            # Druga linia obrony: nawet gdy `run_repo` zawiedzie w miejscu, którego
            # nie przewidzieliśmy, pozostałe repozytoria MUSZĄ się policzyć.
            # Wynik ma ten sam kształt co normalny, więc raport i mianownik
            # (repo z `error_infra` wypada) działają bez zmian.
            results.append({
                "repo": repo.name, "passed": False, "finished": False, "finish_summary": "",
                "steps_used": 0, "steps_budget": max_steps or settings.swe_budget_steps,
                "tokens_out": 0, "wall_s": 0.0,
                "grade": {"passed": False, "tests_passed": 0, "tests_failed": 0,
                          "tests_total": 0, "zmierzone": False,
                          "output": f"nie oceniano — {type(exc).__name__}: {exc}",
                          "grade_wall_s": 0.0},
                "error": f"repo przerwane: {type(exc).__name__}: {exc}",
                "error_infra": True, "trace": [],
            })

    # Wada #52: repozytorium z błędem INFRASTRUKTURY nie jest porażką modelu.
    # Mianownik to tylko ocenione repozytoria — inaczej pad serwera w połowie
    # przebiegu dawał „0/3 rozwiązanych (0,00%)” i wyglądał jak słaby model.
    ocenione = [r for r in results if not r.get("error_infra")]
    pominiete = [r for r in results if r.get("error_infra")]
    solved = sum(1 for r in ocenione if r["passed"])
    tests_passed = sum(r["grade"]["tests_passed"] for r in ocenione)
    tests_total = sum(r["grade"]["tests_total"] for r in ocenione)
    niezmierzone = [r["repo"] for r in ocenione if not r["grade"].get("zmierzone", True)]
    from .sandbox import exec_policy
    policy = exec_policy()
    # Para pokrycia warstwy mini-SWE (pkt 3 kontraktu). `coverage_pct` liczy
    # repo, które wróciły z oceną, względem wszystkich wybranych; `total` dalej
    # pozostaje mianownikiem WYNIKU — te dwie liczby różnią się celowo.
    # `None` przy pustym wyborze, nie 0,00 — zero repozytoriów to NIE JEST
    # „pokrycie zerowe”, tylko brak pomiaru (to samo rozróżnienie co w wadzie #52).
    pokrycie_swe = round(100.0 * len(ocenione) / len(picked), 2) if picked else None
    deklaracja_pokrycia = {"coverage_basis": BAZA_PLAN, "coverage_pct": pokrycie_swe}
    return {
        "ok": True,
        "execution_mode": policy["mode"], "unsafe_exec": policy["unsafe"],
        "safe": not policy["unsafe"] and policy["isolated"],
        "solved": solved,
        "total": len(ocenione),
        "pct": round(100.0 * solved / len(ocenione), 1) if ocenione else 0.0,
        # PUNKT 3 KONTRAKTU: `total` jest mianownikiem WYNIKU (tylko repo bez
        # awarii infrastruktury — wada #52), więc bez planu nie widać, ile
        # repozytoriów w ogóle nie wróciło. Para `solved/total` przy 5 zaplanowanych
        # i 2 ocenionych znaczy co innego niż przy 5 ocenionych.
        "planned_repos": len(picked),
        "scored_repos": len(ocenione),
        "coverage_basis": BAZA_PLAN,
        "coverage_pct": pokrycie_swe,
        "coverage_state": stan_pokrycia(deklaracja_pokrycia),
        "tests_passed": tests_passed,
        "tests_total": tests_total,
        # repozytoria wyłączone z mianownika + powód (widoczne w raporcie)
        "infra_error_repos": [r["repo"] for r in pominiete],
        "infra_errors": {r["repo"]: (r.get("error") or "")[:200] for r in pominiete},
        # UWAGA: `tests_pct` to udział ZDAŃ w testach, NIE wynik zadania. Przy trzech
        # repozytoriach różnej wielkości może się mocno rozjechać z `pct`
        # (zmierzone: 2/3 rozwiązanych repo = 66,7%, ale tylko 18/50 testów = 36,0%,
        # bo duże nierozwiązane repo zabiera mianownik). Ranking używa `pct` —
        # `tests_pct` jest wyłącznie informacją o szczegółowości oceny.
        "tests_pct": round(100.0 * tests_passed / tests_total, 1) if tests_total else 0.0,
        # repozytoria, w których testy się NIE URUCHOMIŁY (np. agent zepsuł import) —
        # ich 0/0 znaczy „nie zmierzono”, a nie „zero punktów”
        "niezmierzone": niezmierzone,
        "repos": results,
    }
