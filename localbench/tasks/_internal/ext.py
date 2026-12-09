"""Narzędzia oceny dla nowych dziedzin (matematyka, fizyka, regex, shell, LLM/AI, JS, MSBuild).

Wszystkie evaluatory są deterministyczne i wymagają *treści merytorycznej*:
sama liczba bez uzasadnienia dostaje część punktów, ale odpowiedź „nie wiem” zawsze 0.
"""
from __future__ import annotations

import json
import math
import re
import threading
from typing import Callable

from localbench.static_eval import trafienie
from localbench.util import extract_code, numbers

# ── kopia z dawnego shell/shells.py (podział P3: kopiuj, nie importuj)
def _extract_script(text: str) -> str:
    """Wyciaga skrypt z odpowiedzi: dowolne ogrodzenie kodu (bash/sh/shell/zsh, ale tez brak jezyka)."""
    body = text or ""
    match = re.search(r"```[a-zA-Z0-9_+-]*\s*\n(.*?)```", body, flags=re.S)
    return match.group(1) if match else body

# ── kopia z dawnego shell/shells.py (podział P3: kopiuj, nie importuj)
def _run_bash(script: str, data_files: dict[str, str], checks: list[tuple[str, str]],
              timeout_s: int = 30) -> tuple[float, str]:
    """Uruchamia skrypt bash w piaskownicy (allowlista poleceń, tmpdir, bez sieci)."""
    from localbench.sandbox import run_bash_sandboxed

    return run_bash_sandboxed(script, data_files, checks, timeout_s=timeout_s)


# ------------------------------------------------------------------ liczby
def num(expected: float, tol: float = 1e-6, weight_values: float = 0.7) -> Callable[[str, str], tuple[float, str]]:
    """Ocena liczbowa: pierwsza liczba w odpowiedzi musi być poprawna (tolerancja)."""

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        from localbench.util import has_asserted_number

        body = text or ""
        if not body.strip() or _is_refusal(body):
            return 0.0, "brak odpowiedzi / odmowa"
        found = numbers(body)
        if not found:
            return 0.0, f"brak liczby (oczekiwano {expected:g})"
        # F0017: liczba odrzucona ("nie 413", "5050 to błędny") nie jest twierdzeniem.
        hit = has_asserted_number(body, expected, tol)
        return (1.0 if hit else 0.0), (
            f"{'trafiono' if hit else 'błąd'}: oczekiwano {expected:g}, znaleziono {found[:6]}"
        )

    _ev.kind = "numeric"  # type: ignore[attr-defined]
    _ev.expected = expected  # type: ignore[attr-defined]
    _ev.tolerance = tol  # type: ignore[attr-defined]  # metadane dla TaskSpec, bez zmiany oceny
    return _ev


def num_any(values: list[float], tol: float = 1e-6) -> Callable[[str, str], tuple[float, str]]:
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        from localbench.util import has_asserted_number

        body = text or ""
        if not body.strip() or _is_refusal(body):
            return 0.0, "brak odpowiedzi / odmowa"
        found = numbers(body)
        for v in values:
            if has_asserted_number(body, v, tol):
                return 1.0, f"trafiono {v:g}"
        return 0.0, f"oczekiwano jednej z {values}, znaleziono {found[:6]}"

    return _ev


def num_plus(expected: float, tol: float = 1e-6, need_words: list[str] | None = None,
             partial: float = 0.75) -> Callable[[str, str], tuple[float, str]]:
    """Liczba + ślad uzasadnienia (jedno ze słów). Sama liczba daje `partial`."""
    words = need_words or []

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        from localbench.util import has_asserted_number

        body = text or ""
        if not body.strip() or _is_refusal(body):
            return 0.0, "brak odpowiedzi / odmowa"
        found = numbers(body)
        if not found:
            return 0.0, f"brak liczby (oczekiwano {expected:g})"
        # F0017: liczba odrzucona nie jest twierdzeniem.
        hit = has_asserted_number(body, expected, tol)
        if not hit:
            return 0.0, f"błąd: oczekiwano {expected:g}, znaleziono {found[:5]}"
        low = body.lower()
        if words and not any(w in low for w in words):
            return partial, f"dobra liczba ({expected:g}), brak uzasadnienia"
        return 1.0, f"poprawnie {expected:g}" + (" + uzasadnienie" if words else "")

    return _ev


def git_required_actions(base, kind: str):
    """Konserwatywna statyczna kontrola argumentów, nie wykonuje powłoki."""
    def _ev(text: str, reference: str = '') -> tuple[float, str]:
        original_score, detail = base(text, reference)
        # Komentarz nie jest poleceniem; separator linii/&&/; rozdziela polecenia.
        body = '\n'.join(line.split('#', 1)[0] for line in (text or '').splitlines())
        commands = re.findall(r'\bgit\s+[^\n;&`]+', body, re.I)
        def matches(pattern):
            return any(re.search(pattern, cmd, re.I) for cmd in commands)
        if kind == 'stash':
            flags = matches(r'\bgit\s+stash\s+(?:push\s+)?(?:[^\n]*?\s)?(?:-u|--include-untracked|-a|--all)(?:\s|$)')
            switch = matches(r'\bgit\s+(?:switch|checkout)\s+hotfix\b')
            back = matches(r'\bgit\s+(?:switch|checkout)\s+-(?:\s|$)')
            apply = matches(r'\bgit\s+stash\s+(?:pop|apply)\b')
            ok = flags and switch and back and apply
        elif kind == 'tag':
            tag = matches(r'\bgit\s+tag\b(?=[^\n]*\bv1\.0\.0\b)(?=[^\n]*(?:-a\b|--annotate\b|-m\s))(?=[^\n]*-m\s+[\'"]?Release 1\.0\.0[\'"]?(?:\s|$))')
            push = matches(r'\bgit\s+push\s+origin\s+(?:v1\.0\.0\b|--tags\b|refs/tags/v1\.0\.0\b)')
            ok = tag and push
        elif kind == 'init':
            init = matches(r'\bgit\s+init\b')
            add = matches(r'\bgit\s+add\s+(?:\.(?:\s|$)|-A(?:\s|$)|--all(?:\s|$))')
            commit = matches(r'\bgit\s+commit\b[^\n]*\s-m\s+[\'"]?init[\'"]?(?:\s|$)')
            ok = init and add and commit
        elif kind == 'merge':
            add = matches(r'\bgit\s+add\s+(?:a\.txt\b|\.(?:\s|$)|-A(?:\s|$)|--all(?:\s|$))')
            complete = matches(r'\bgit\s+(?:commit\b|merge\s+--continue\b)')
            ok = add and complete
        else:
            raise ValueError(kind)
        if not ok:
            return min(original_score, 0.5), 'brak wymaganego działania/argumentu Git: ' + detail
        return original_score, detail
    _ev.pairs = getattr(base, 'pairs', [])
    _ev.kind = getattr(base, 'kind', 'keywords')
    return _ev


def _is_refusal(body: str) -> bool:
    """Czy to odmowa (a nie odpowiedź)?

    UWAGA na `len(low) < 2`: wcześniej odrzucało to KAŻDĄ odpowiedź krótszą niż
    2 znaki — czyli samo „2” albo „5” dostawało 0.0 z komunikatem „brak
    odpowiedzi / odmowa”, mimo że dla zadań typu „Wynik: <liczba>” to jest
    odpowiedź w pełni poprawna, tylko bez ozdobników. Samotna cyfra musi przejść.
    """
    low = body.lower().strip()
    if low in {"nie wiem", "nie wiem.", "nie potrafię", "nie wiem jak to policzyć."}:
        return True
    return not low   # puste = brak odpowiedzi; krótka cyfra NIE jest odmową


# Model czasem odpowiada wywołaniem narzędzia zamiast treścią — mimo że ani
# prompt, ani konfiguracja nie deklarują żadnych narzędzi. W przebiegu
# 20261111-214702 było tak w 87 z 1455 odpowiedzi (6,0%). Liczby w `arguments`
# nie są wynikiem, więc nie mogą łapać punktu.
_WYWOLANIE_NARZEDZIA = re.compile(
    r'\{\s*"name"\s*:\s*"[^"]+"\s*,\s*"arguments"\s*:', re.S)


# --------------------------------------------------------------- słowa-klucze
def kw(pairs: list[tuple[str, list[str]]], min_frac: float = 0.999,
       forbidden: list[str] | None = None) -> Callable[[str, str], tuple[float, str]]:
    """Ogólny oceniacz: lista (etykieta, [akceptowane słowa]) — każde musi wystąpić."""
    forbidden = forbidden or []

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = (text or "").lower()
        if len(body.strip()) < 3:
            return 0.0, "pusta odpowiedź"
        notes, hits = [], 0
        for label, words in pairs:
            # UWAGA: `body` to samo `.lower()` (diakrytyki ZOSTAJĄ), więc wzorce
            # normalizujemy tą samą funkcją — inaczej „pięć” i „piec” to dwa różne klucze.
            ok = any(trafienie(w, body, lambda s: (s or "").lower()) for w in words)
            hits += ok
            notes.append(f"{label}={'ok' if ok else 'NIE'}")
        if any(f.lower() in body for f in forbidden):
            return 0.0, "odpowiedź zawiera niedozwolone uproszczenie: " + ", ".join(
                f for f in forbidden if f.lower() in body)
        return hits / len(pairs), " | ".join(notes)

    _ev.min_frac = min_frac  # type: ignore[attr-defined]
    _ev.kind = "keywords"  # type: ignore[attr-defined]
    _ev.pairs = pairs  # type: ignore[attr-defined]
    return _ev


# ------------------------------------------------------------- python / node
# ------------------------------------------------------- negacja pojęć (#83)
# Ocena zewnętrzna, P0: „A false RAG answer asserting that RAG has no chunking,
# embeddings or retrieval, adds no prompt context, and that hallucinations do
# not exist scores 1.0." Zmierzone: `kw()` liczyła SAME OBECNOŚCI SŁÓW, więc
# zdanie „RAG nie ma chunkingu" dawało punkt za „chunking". `forbidden=` nie
# pomaga, bo zakazane słowa to te same, których wymagamy.
#
# To NIE jest globalna naprawa 1490 zadań (wymaga niezależnej redakcji treści) —
# to opt-in dla zadań, w których zaprzeczenie istnienia pojęcia jest jawnym
# błędem merytorycznym. Wzorce celowo wąskie: poprawna referencja zawiera
# „retrieval nie trafia w potrzebny fragment" i „kontekst nie zawiera
# odpowiedzi" — tych zdań NIE wolno potraktować jako zaprzeczenia RAG.
_POJECIA = r"(chunk|embed|wektor|retriev|wyszuki|indeks|kontekst|prompt|halucyn|rag)"
_CZASOWNIKI = (r"(?:uzywa|uzywaja|stosuje|stosuja|potrzebuje|potrzebuja|wymaga|"
               r"wymagaja|ma|maja|posiada|posiadaja|dodaje|dodaja|wstrzykuje|"
               r"pobiera|tworzy|robi|przeprowadza|istnieje|istnieja)")
_WZORCE_ZAPRZECZEN = [
    # „RAG nie ma chunkingu", „nie używa embeddingów", „bez retrievalu".
    # UWAGA (zmierzone): gołe `\bnie\b ... pojęcie` odrzucało POPRAWNĄ
    # referencję — „słaby retrieval (nie trafia w potrzebny fragment), plus
    # halucynacje...". Dlatego „nie" musi być przy czasowniku ISTNIENIA/UŻYCIA,
    # a „bez/brak" mogą stać samodzielnie.
    re.compile(r"\b(?:bez|brak)\b[^.!?]{0,30}?" + _POJECIA),
    re.compile(r"\bnie\s+" + _CZASOWNIKI + r"\b[^.!?]{0,45}?" + _POJECIA),
    # „halucynacje nie istnieją", „embeddingi nie są potrzebne"
    re.compile(_POJECIA + r"[^.!?]{0,35}?\bnie\s+"
               r"(?:istnieja|istnieje|wystepuja|wystepuje|sa|są|potrzebne|"
               r"potrzebny|uzywane|stosowane|wymagane)\b"),
    # jawne odwrócenie sensu (próbka audytu i oceny zewnętrznej)
    re.compile(r"\b(?:nieprawda|odwrotnie|przeciwnie|not true|false|incorrect)\b"),
    # `audit_answers.flip_semantics()` zamienia „nie" → „tak" także wewnątrz
    # POPRAWNEJ referencji („nie trafia w potrzebny fragment" → „tak trafia").
    # Zmierzone: taka próbka wciąż dostawała 1.0. Ślad odwrócenia jest
    # jednoznaczny, bo „tak trafia/tak zawiera" nie jest poprawną polszczyzną.
    re.compile(r"\btak\s+(?:trafia|zawiera|istnieje|dziala|uzywa|stosuje|"
               r"potrzebuje|wymaga|pobiera|generuje)\b"),
]


def _znajdz_zaprzeczenie_pojec(text: str) -> str | None:
    from localbench.static_eval import _norm
    body = _norm(text)
    for rx in _WZORCE_ZAPRZECZEN:
        m = rx.search(body)
        if m:
            return m.group(0)[:80]
    return None


def kw_negacja(pairs: list[tuple[str, list[str]]], min_frac: float = 0.999,
               forbidden: list[str] | None = None):
    """`kw()` + odporność na zaprzeczenie ISTNIENIA/UŻYCIA pojęć (wada #83).

    Używać tylko tam, gdzie odpowiedź zaprzeczająca pipeline'owi jest błędem
    merytorycznym, a nie poprawną odpowiedzią przeczącą (np. „nie, nie wolno").
    """
    bazowy = kw(pairs, min_frac=min_frac, forbidden=forbidden)

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        z = _znajdz_zaprzeczenie_pojec(text or "")
        if z:
            return 0.0, "zaprzeczenie istnienia/użycia pojęcia: " + z
        return bazowy(text, _r)

    _ev.min_frac = min_frac          # type: ignore[attr-defined]
    # `kind` ZOSTAJE "keywords": `tools/audit_answers.py::build_cases` używa go
    # do dokładania 5 próbek (podmieniona liczba, brak konceptu #1..#4).
    # Zmiana nazwy wyłączała je po cichu — zmierzone: 12119 → 12115 próbek.
    _ev.kind = "keywords"           # type: ignore[attr-defined]
    _ev.negacja_pojec = True       # type: ignore[attr-defined]
    _ev.pairs = pairs               # type: ignore[attr-defined]
    return _ev


def py_eval(test_code: str) -> Callable[[str, str], tuple[float, str]]:
    """Wyciąga kod python z odpowiedzi i uruchamia testy w subprocess."""
    from localbench.quality import _run_python

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        src = extract_code(text or "", ("python", "py")) or ""
        if not src.strip():
            return 0.0, "brak kodu python w odpowiedzi"
        ok, detail = _run_python(src, test_code)
        return (1.0 if ok else 0.0), detail[:600]

    _ev.requires_exec = True  # type: ignore[attr-defined]
    return _ev


def js_eval(prompt_check: str, test_js: str, *, export_names: tuple[str, ...] = (),
            prelude_js: str = '') -> Callable[[str, str], tuple[float, str]]:
    """Uruchamia kod JS w node; opcjonalnie testuje rzeczywiste eksporty modułu.

    Domyślny tryb zachowuje zgodność ze starymi wywołaniami; podane nazwy są
    statycznymi nazwami zaufanego testu, nie danymi kandydata. Testy są
    ograniczonymi przykładami, a nie dowodem na dowolny kod JavaScript.
    """
    import os
    import re
    import secrets
    import subprocess
    import tempfile

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        src = extract_code(text or "", ("js", "javascript", "mjs", "node")) or ""
        if not src.strip():
            return 0.0, "brak kodu JS w odpowiedzi"
        from localbench.native import _which
        node = _which("node")
        if not node:
            # Był tu fallback „ocena strukturalna”: 1.0, jeśli w kodzie jest wzorzec.
            # To dawało PEŁNY PUNKT bez uruchomienia (np. js-flatten z błędem
            # `deep`/`depth` dostał 1.0, a testy node wywalają go na 0.0).
            # Zadanie jest wykonywalne, więc brak narzędzia = brak oceny (jak przy kompilatorach).
            from localbench.native_ext import ToolchainMissing
            raise ToolchainMissing("brak node w PATH (wymagany do uruchomienia testów JS)")
        # Prosty znacznik ukończenia zaufanych asercji: kandydat wypisujący
        # samo PASS i kończący proces przed testami nie zalicza zadania.
        # Kandydat widzi plik testowy w workerze, więc nie jest to odporna
        # kryptograficznie granica przeciw aktywnemu fałszowaniu harnessu.
        marker = '__LB_JS_PASS_' + secrets.token_hex(16) + '__'
        pass_call = re.compile(r'''\bconsole\s*\.\s*log\s*\(\s*(['"])PASS\1\s*\)''')
        # Przepisujemy wyłącznie kod zaufanego testu, nie zawartość jego
        # komentarzy i zwykłych stringów. To wciąż nie jest pełny lexer JS.
        parts, marked, i = [], 0, 0
        while i < len(test_js):
            if test_js.startswith('//', i):
                end = test_js.find('\n', i)
                end = len(test_js) if end < 0 else end
            elif test_js.startswith('/*', i):
                end = test_js.find('*/', i + 2)
                end = len(test_js) if end < 0 else end + 2
            elif test_js[i] in "'\"`":
                quote, end = test_js[i], i + 1
                while end < len(test_js):
                    if test_js[end] == '\\':
                        end += 2
                    elif test_js[end] == quote:
                        end += 1
                        break
                    else:
                        end += 1
            else:
                match = pass_call.match(test_js, i)
                if match:
                    parts.append("console.log('PASS " + marker + "')")
                    marked += 1
                    i = match.end()
                    continue
                end = i + 1
            parts.append(test_js[i:end])
            i = end
        trusted_test = ''.join(parts)
        with tempfile.TemporaryDirectory(prefix="lb-js-") as tmp:
            path = os.path.join(tmp, "solution.mjs")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(src + "\n")
            # Dla zadań wymagających eksportu test jest odrębnym modułem;
            # deklaracja lokalna bez eksportu nie wystarczy. Stare wywołania
            # bez export_names zachowują dotychczasowy tryb zgodności.
            with open(os.path.join(tmp, "test.mjs"), "w", encoding="utf-8") as fh:
                if export_names:
                    if not all(re.fullmatch(r'[A-Za-z_$][A-Za-z0-9_$]*', n) for n in export_names):
                        raise ValueError('nieprawidłowa nazwa eksportu w zaufanym teście')
                    # Dynamic import: zaufany prelude (np. wirtualny zegar)
                    # musi działać zanim moduł kandydata przechwyci globalne API.
                    fh.write(prelude_js + "\nconst { " + ", ".join(export_names) + " } = await import('./solution.mjs');\n" + trusted_test + "\n")
                else:
                    fh.write(src + "\n\n" + trusted_test + "\n")
            from localbench.sandbox import (_clean_env, _limits_kwargs, worker_run,
                                   require_host_isolation as _wymagaj)
            from localbench.isolated_worker import WorkerUnavailable
            from localbench.native_ext import ToolchainMissing
            _odmowa = _wymagaj()
            if _odmowa:
                raise ToolchainMissing(_odmowa["output"])
            try:
                node = os.path.realpath(node)
                def run_node(*args, cwd=tmp):
                    return worker_run([node, *args], cwd=cwd, timeout=25,
                                      readonly=(os.path.dirname(node),),
                                      env=_clean_env(), **_limits_kwargs(1024))

                proc = run_node("test.mjs")
                if proc.returncode != 0:
                    # Check in a clean fixture directory: the candidate cannot
                    # make its own program's diagnostic an infrastructure error.
                    with tempfile.TemporaryDirectory(prefix="lb-js-control-") as control_dir:
                        try:
                            probe = run_node("--input-type=module", "-e", "console.log(42)", cwd=control_dir)
                        except subprocess.TimeoutExpired as exc:
                            raise ToolchainMissing("Node: przekroczono limit zaufanej próby startu") from exc
                    if probe.returncode != 0 or (probe.stdout or '').strip() != '42':
                        raise ToolchainMissing("Node nie przeszedł próby uruchomienia: "
                                               + (probe.stderr or probe.stdout or '').strip()[:500])
            except subprocess.TimeoutExpired:
                return 0.0, "TIMEOUT node"
            except (WorkerUnavailable, OSError) as exc:
                raise ToolchainMissing(str(exc)) from exc
            out = (proc.stdout or "") + (proc.stderr or "")
            # Stare niestandardowe testy bez rozpoznawalnego console.log(PASS)
            # zachowują dotychczasowy kontrakt; zadania shardu używają znacznika.
            passed = (('PASS ' + marker) in (proc.stdout or '').splitlines()) if marked else ('PASS' in out)
            if passed and proc.returncode == 0:
                return 1.0, "testy node: PASS"
            return 0.0, "testy node: " + out.strip()[:500] if out.strip() else "brak wyjścia"

    _ev.requires_exec = True  # type: ignore[attr-defined]
    return _ev


# ------------------------------------------------------------------ git (real)
def git_eval(setup: list[str], answer: list[str], checks: list[str]) -> Callable[[str, str], tuple[float, str]]:
    """Realnie wykonuje polecenia git w tmpdir.

    setup   - polecenia przygotowujące repozytorium (wykonywane od razu, więc generatory
              muszą być identyczne przy każdym wywołaniu; używamy stałych dat).
    answer  - polecenia, których poprawność sprawdzamy (to jest "wzorcowa odpowiedź").
    checks  - warunki: 'out:<tekst>', 'rc:0', 'branch:<nazwa>', 'commit:<msg>', 'file:<ścieżka>'
    """
    import os
    import shutil
    import subprocess
    import tempfile

    ENV = {
        "GIT_AUTHOR_NAME": "Bench", "GIT_AUTHOR_EMAIL": "bench@example.com",
        "GIT_COMMITTER_NAME": "Bench", "GIT_COMMITTER_EMAIL": "bench@example.com",
        "GIT_AUTHOR_DATE": "2026-01-01T10:00:00 +0000",
        "GIT_COMMITTER_DATE": "2026-01-01T10:00:00 +0000",
        "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null",
        "GIT_TERMINAL_PROMPT": "0",
    }

    def _run(cmds: list[str], cwd: str) -> tuple[int, str]:
        out = ""
        for cmd in cmds:
            from localbench.sandbox import _clean_env, _limits_kwargs, worker_run
            from localbench.isolated_worker import WorkerUnavailable
            from localbench.native_ext import ToolchainMissing
            try:
                proc = worker_run(["bash", "--noprofile", "--norc", "-c", cmd], cwd=cwd,
                                  timeout=40, env={**_clean_env(), **ENV}, **_limits_kwargs(512))
            except (WorkerUnavailable, OSError) as exc:
                raise ToolchainMissing(str(exc)) from exc
            out += (proc.stdout or "") + (proc.stderr or "")
            if proc.returncode != 0:
                return proc.returncode, out
        return 0, out

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        # (#90) git uruchamia powloke w katalogu z odpowiedzia — bez
        # zweryfikowanej izolacji hosta odmawiamy, nie zgadujemy po allowliscie.
        from localbench.sandbox import require_host_isolation as _wymagaj
        _odmowa = _wymagaj()
        if _odmowa:
            return 0.0, _odmowa["output"]
        body = text or ""
        if not body.strip():
            return 0.0, "pusta odpowiedź"
        if not shutil.which("git"):
            return 0.0, "brak git w PATH"
        cmds = _extract_commands(body)
        if not cmds:
            return 0.0, "brak poleceń git w odpowiedzi"
        with tempfile.TemporaryDirectory(prefix="lb-git-") as tmp:
            rc, out = _run(setup, tmp)
            if rc != 0:
                # `setup` to komendy HARNESSU (fixture repo), niezależne od
                # odpowiedzi modelu. rc!=0 oznacza więc awarię środowiska, a nie
                # złą odpowiedź: musi wypaść z mianownika jako INFRASTRUKTURA
                # (README: „Brak potrzebnego narzędzia to pominięcie
                # infrastrukturalne”), a nie obciążać modelu zerem.
                from localbench.infra import GradingInfrastructure
                raise GradingInfrastructure(f"BŁĄD HARNESSU (setup): {out[-200:]}")
            rc, out = _run(cmds, tmp)
            hits, notes = 0, []
            mandatory_failed = False
            for check in checks:
                kind, _, value = check.partition(":")
                if kind == "out":
                    ok = value in out
                elif kind == "rc":
                    ok = rc == int(value or 0)
                    if not ok:
                        mandatory_failed = True
                elif kind == "branch":
                    _, got = _run(["git rev-parse --abbrev-ref HEAD"], tmp)
                    ok = got.strip() == value
                elif kind == "commit":
                    _, got = _run(["git log -1 --pretty=%s"], tmp)
                    ok = value in got
                elif kind == "file":
                    from localbench.util import safe_join
                    try:
                        ok = os.path.exists(safe_join(tmp, value))
                    except ValueError:
                        ok = False
                elif kind in ("cmd", "mustcmd"):  # cmd:<polecenie bash>::<oczekiwany fragment wyniku>
                    cmd, _, want = value.partition("::")
                    check_rc, got = _run([cmd], tmp)
                    ok = check_rc == 0 and ((want in got) if want else (got.strip() == ""))
                    if kind == "mustcmd" and not ok:
                        mandatory_failed = True
                elif kind == "grep":  # grep:<plik>::<tekst>
                    from localbench.util import safe_join
                    name, _, needle = value.partition("::")
                    try:
                        path = safe_join(tmp, name)
                        ok = os.path.exists(path) and needle in open(path, encoding="utf-8", errors="replace").read()
                    except (ValueError, OSError):
                        ok = False
                else:
                    ok = False
                hits += ok
                notes.append(f"{check[:40]}={'ok' if ok else 'NIE'}")
            score = hits / len(checks) if checks else 0.0
            if mandatory_failed:
                score = min(score, 0.5)
            return score, f"{score:.0%} | " + " | ".join(notes) + f"\n{out[:400]}"

    _ev.checks = tuple(checks)  # type: ignore[attr-defined]
    _ev.answer = answer  # type: ignore[attr-defined]
    _ev.requires_exec = True  # type: ignore[attr-defined]
    return _ev


def _extract_commands(text: str) -> list[str]:
    """Zbiera polecenia z bloków kodu; obsługuje heredoc (`cat > plik <<'EOF' ... EOF`).

    Dozwolone są tylko polecenia z bezpiecznej listy (git, cat, printf, echo, mkdir, touch, cd),
    a całość i tak wykonuje się w tymczasowym katalogu.
    """
    ALLOWED = ("git ", "cat ", "printf ", "echo ", "mkdir ", "touch ", "cd ")
    blocks = re.findall(r"```[a-zA-Z]*\s*\n(.*?)```", text, flags=re.S)
    source = "\n".join(blocks) if blocks else text
    cmds: list[str] = []
    lines = source.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        i += 1
        stripped = line.strip()
        if stripped.startswith("$ "):
            stripped = stripped[2:].strip()
        if not stripped or stripped.startswith("#"):
            continue
        if not stripped.lower().startswith(ALLOWED):
            continue
        heredoc = re.search(r"<<-?\s*['\"]?(\w+)['\"]?", stripped)
        if heredoc:
            terminator = heredoc.group(1)
            body = [stripped]
            while i < len(lines):
                part = lines[i]
                i += 1
                body.append(part)
                if part.strip() == terminator:
                    break
            cmds.append("\n".join(body))
        else:
            cmds.append(stripped)
    return cmds


# -------------------------------------------------------------- shell/linux
def sh_eval_from(evaluator: Callable[[str, str], tuple[float, str]]) -> Callable[[str, str], tuple[float, str]]:
    """Opakowanie: dla odpowiedzi bez ogrodzenia ``` owija caly tekst w blok bash."""
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = text or ""
        if "```" not in body and body.strip():
            body = "```bash\n" + body + "\n```"
        return evaluator(body)
    _ev.requires_exec = True  # type: ignore[attr-defined]
    return _ev


def sh_eval(test_code: str) -> Callable[[str, str], tuple[float, str]]:
    """Wyciąga blok bash i uruchamia go w tmpdir, sprawdzając warunki z test_code."""

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        script = extract_code(text or "", ("bash", "sh", "shell")) or ""
        if not script.strip():
            return 0.0, "brak skryptu bash"
        return _run_bash(script, test_code.get("files", {}), test_code.get("checks", []))

    _ev.requires_exec = True  # type: ignore[attr-defined]
    return _ev


# ----------------------------------------------------------- regex (python)
def rx(pairs: list[tuple[str, bool]]) -> Callable[[str, str], tuple[float, str]]:
    """Ocenia wyrażenie regularne: pairs = [(tekst, czy_ma_się_dopasować)].

    Model podaje wzorzec w ```regex``` (lub w pierwszej linii). Testujemy `re.search`
    (dla negatywnych — brak dopasowania). Traktujemy to jako egzamin z regeksów,
    a nie z formatu: akceptujemy każdy wzorzec, który spełnia kryteria.
    """

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = text or ""
        # B.3: DYREKTYWA JĘZYKOWA NIE JEST WZORCEM. Odkąd `build_user_prompt()`
        # dokleja na początek „[Język: …]”, model potrafi ją przepisać — a gdy
        # w odpowiedzi nie ma bloku ```regex```, `rx()` bierze PIERWSZĄ LINIĘ
        # jako wzorzec. Linia „[Język: odpowiedź po polsku.]” kompiluje się jako
        # wyrażenie regularne (klasa znaków) i dawała 0,75 punktu.
        body = "\n".join(ln for ln in body.splitlines()
                         if not ln.strip().startswith("[Język:"))
        if not body.strip():
            return 0.0, "pusta odpowiedź"
        if re.search(r"nie wiem|nie potrafi|nie umiem|nie jestem w stanie", body, re.I):
            return 0.0, "odmowa odpowiedzi"
        pattern = extract_code(body, ("regex", "re", "python", "py")) or ""
        if not pattern.strip():
            first = next((ln.strip().strip("`") for ln in body.splitlines() if ln.strip()), "")
            # pierwsza linia musi WYGLADAC na wyrazenie regularne (nie belkot, nie zdanie)
            looks_like_regex = (
                len(first) >= 2
                and len(first) <= 300
                and bool(re.search(r"[\^$\\[\](){}|*+?]", first))
                and not re.search(r"\s{2,}", first)
            )
            if not looks_like_regex:
                return 0.0, "brak wzorca wyrażenia regularnego w odpowiedzi"
            pattern = first
        pattern = pattern.strip().splitlines()[0].strip() if pattern.strip() else ""
        pattern = pattern.strip("`'\"")
        if not pattern:
            return 0.0, "brak wzorca"
        try:
            compiled = re.compile(pattern)
        except re.error as exc:
            return 0.0, f"wzorzec się nie kompiluje: {exc}"
        # WZORZEC, KTÓRY DOPASOWUJE PUSTY CIĄG, DOPASOWUJE WSZYSTKO. `()()()` i
        # pusta grupa przechodziły przez `search` na każdym tekście, także tam,
        # gdzie odpowiedź miała NIE pasować — zmierzone: „()()()" dostawało 0,75
        # w `rx-slowa-palindrom` i 0,60 w `rx-pulapka-cena`. Taki wzorzec nic nie
        # znaczy, więc nie jest rozwiązaniem, niezależnie od reszty tekstu.
        if compiled.search("") is not None:
            return 0.0, f"wzorzec dopasowuje pusty ciąg, więc dopasuje wszystko: {pattern[:40]!r}"
        hits, notes = 0, []
        for sample, should in pairs:
            got = bool(compiled.search(sample))
            ok = got == should
            hits += ok
            notes.append(f"{sample[:18]!r}={'ok' if ok else ('NIE (brak dopasowania)' if should else 'NIE (dopasował)')}")
        score = hits / len(pairs)
        # wzorzec, ktory nie lapie zadnego przypadku pozytywnego, nie jest rozwiazaniem
        positives = [s_ for s_, should_ in pairs if should_]
        if positives and not any(compiled.search(s_) for s_ in positives):
            return 0.0, "wzorzec nie dopasowuje żadnego poprawnego przypadku | " + " | ".join(notes)
        if score < 0.5:
            return 0.0, "wzorzec spełnia mniej niż połowę kryteriów | " + " | ".join(notes)
        return score, " | ".join(notes)

    return _ev


# ------------------------------------------------------- LLM/AI (słowa klucze)
def llm_kw(pairs: list[tuple[str, list[str]]], forbid: list[str] | None = None):
    return kw(pairs, forbidden=forbid)


# ------------------------------------------------------------------- JSON
def json_exact(expected: dict) -> Callable[[str, str], tuple[float, str]]:
    """Odpowiedź musi być poprawnym JSON-em (może być w bloku kodu) równym wzorcowi."""

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = text or ""
        candidates = [extract_code(body, ("json", "")) or "", body]
        for cand in candidates:
            cand = cand.strip()
            if not cand.startswith("{"):
                start = cand.find("{")
                if start < 0:
                    continue
                cand = cand[start:]
            try:
                data = json.loads(cand)
            except Exception:
                continue
            if data == expected:
                return 1.0, "JSON zgodny ze wzorcem"
            return 0.0, f"JSON inny niż wzorzec (klucze: {sorted(data) if isinstance(data, dict) else type(data).__name__})"
        return 0.0, "brak poprawnego JSON-a w odpowiedzi"

    return _ev


# -------------------------------------------------------------- MSBuild
def msbuild_kw(pairs: list[tuple[str, list[str]]], forbid: list[str] | None = None):
    return kw(pairs, forbidden=forbid)


# ------------------------------------------------ wskazywanie miejsca wyniku
# Wszystkie wzorce w JEDNEJ niezmiennej krotce, budowanej raz i publikowanej
# jednym przypisaniem (patrz `_lazy_re`).
_WZORCE = None
_WZORCE_LOCK = threading.Lock()


def _lazy_re():
    """Kompiluje wzorce raz i zwraca kompletną krotkę `(boxed, final)`.

    Poprzednia wersja trzymała cztery OSOBNE globalne zmienne i sprawdzała
    tylko `_RE_BOXED`, ale zwracała też `_RE_FINAL`. Przy `--jobs > 1` wątek B
    mógł wejść w moment, gdy `_RE_BOXED` było już ustawione, a `_RE_FINAL`
    jeszcze nie — i dostać `None` w miejsce skompilowanego wyrażenia
    (`AttributeError: 'NoneType' object has no attribute 'search'`).
    Rzadkie, więc objawiałoby się jako pojedyncze, niewyjaśnione wyjątki
    w losowych zadaniach matematycznych.

    Teraz cała krotka powstaje lokalnie i jest publikowana JEDNYM przypisaniem:
    albo wątek widzi `None` i policzy sam (pod lockiem), albo gotową krotkę.
    Stanu pośredniego nie ma.
    """
    global _WZORCE
    if _WZORCE is not None:
        return _WZORCE[0], _WZORCE[1]
    with _WZORCE_LOCK:
        if _WZORCE is not None:          # podwójne sprawdzenie
            return _WZORCE[0], _WZORCE[1]
        import re as _re

        # `\\boxed{80}`, `\\fbox{80}` — standardowy sposób oznaczania wyniku w matematyce
        boxed = _re.compile(r"\\(?:boxed|fbox)\s*\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}")
        # Wymagamy separatora (`:`, `=`, `to`, `wynosi`), bo samo „wynik" trafia się
        # w zdaniu „bez wyniku” i wtedy segmentem staje się ogon przypadkowego zdania.
        final = _re.compile(
            r"(?:ostateczn\w*|finaln\w*|prawid\u0142ow\w*)\s+(?:odpowied\u017a|wynik|rezultat|warto\u015b\u0107)?\s*[:=]"
            r"|(?:odpowied\u017a|wynik|rezultat|warto\u015b\u0107|liczba|r\u00f3\u017cnica|suma)\s*[:=]"
            # UWAGA: spójniki („więc”, „zatem”) NIE są wskazaniem wyniku — „więc trzeba
            # 10 kroków” siedzi w środku zdania. Tylko jawne etykiety z dwukropkiem/„=”.
            r"|(?:ostatecznie|finalnie)\s+(?:odpowied\u017a|wynik|rezultat)?\s*[:=]",
            _re.IGNORECASE)
        # przed liczbą nie może stać litera/cyfra: „a5” to nazwa zmiennej, nie wynik „5”
        firstnum = _re.compile(r"(?<![A-Za-zĄĆĘŁ\u0143Ó\u015a\u0179\u017bąćęł\u0144ó\u015b\u017a\u017c_\d])([-\u2212]?\d+(?:[.,]\d+)?)(?![\d])")
        # „rząd = 2”, „x = 15” — ale NIE „a5 = 3 + 4·4” (tam po „=” jest działanie).
        # Dlatego prawa strona musi być pojedynczą liczbą, opcjonalnie z jednostką.
        name_eq = _re.compile(
            r"(?:[A-Za-zĄĆĘŁ\u0143Ó\u015a\u0179\u017bąćęł\u0144ó\u015b\u017a\u017c_]{1,20})\s*=\s*"
            r"(?P<val>[-\u2212]?\d+(?:[.,]\d+)?)(?![\d.,]|\s*[+\-*/^×·])"
        )
        _WZORCE = (boxed, final, firstnum, name_eq)   # komplet albo nic
    return _WZORCE[0], _WZORCE[1]


def _lazy_re_all():
    """Pełna krotka `(boxed, final, firstnum, name_eq)` — dla kodu, który potrzebuje wszystkich."""
    _lazy_re()
    return _WZORCE


def _final_answer_segment(text: str) -> str | None:
    """Fragment, w którym model SAM wskazał wynik — albo `None`, jeśli nie wskazał.

    Kolejność: (1) ostatni `\boxed{…}`, (2) tekst po ostatnim „Odpowiedź:/Wynik:”.
    Ostatni, bo model potrafi po drodze napisać „Odpowiedź częściowa: …”.
    """
    _RE_BOX, _RE_FIN, _RE_FIRSTNUM, _RE_NAME_EQ = _lazy_re_all()
    boxed = _RE_BOX.findall(text or "")
    if boxed:
        return boxed[-1]
    last = None
    for last in _RE_FIN.finditer(text or ""):
        pass
    if last:
        # Bierzemy PIERWSZĄ liczbę po wskazaniu wyniku, nie cały ogon. Sam ogon
        # przepuszczał liczbę z dalszych obliczeń: wzorzec
        # „Wynik: 999 (2¹² = 4096 = 315·13 + 1)” przy oczekiwanej 1 pasował,
        # bo w nawiasie stało „… + 1”. Pierwsza liczba to „999” i tylko ona się liczy.
        tail = text[last.end(): last.end() + 300]
        pierwsza = _RE_FIRSTNUM.search(tail)
        return pierwsza.group(1) if pierwsza else tail
    # 3) format „rząd = 2” / „x = 15” — po „=” stoi sama liczba (nie działanie).
    #    Tylko PRZED pierwszym nawiasem obliczeniowym: bez tego „P = 750 W (W = mgh…)”
    #    zwracało 3000 z nawiasu zamiast 750 z odpowiedzi.
    przed = _before_calc_paren(text or "")
    trafienia = list(_RE_NAME_EQ.finditer(przed))
    if trafienia:
        return trafienia[0].group("val")
    # UWAGA: nie ma tu reguły „pierwsza liczba na początku tekstu”. Próba jej dodania
    # łamała wzorce z działaniami: „det = 3·6 − 8·4 = −14” → 3, „razem 40 s” → 3200.
    # Wzorce, które zaczynają się wynikiem („100 m (90 km/h = …)”), idą ścieżką (2),
    # bo `_before_calc_paren` zostawia im cały tekst — tam liczba stoi na początku.
    return None


def _before_calc_paren(text: str) -> str:
    r"""Tekst przed pierwszym nawiasem OBLICZENIOWYM (nie `\(` z LaTeX-a).

    „Cena: 999 zł (x·1,2 = 96 → x = 80)” → „Cena: 999 zł ”, więc 80 nie ratuje złej odpowiedzi.
    „\( x = 80 \)” → brak cięcia (to LaTeX, nie obliczenia w nawiasie).

    Uwaga: docstring jest RAW (prefiks r), bo w środku są backslashe LaTeX-a —
    bez tego Python zgłasza SyntaxWarning o nieprawidłowej sekwencji ucieczki.
    """
    import re as _re

    for m in _re.finditer(r"\(", text or ""):
        frag = (text or "")[m.end(): m.end() + 120]
        # w środku musi być działanie, inaczej to zwykły nawias tekstowy / LaTeX
        if _re.search(r"[=≈<>]|[+\-*/^]\s*\d|\d\s*[+\-*/^]", frag):
            return (text or "")[: m.start()]
    return text or ""


def has_num(expected: float, tol: float = 1e-9, need_words: list[str] | None = None,
            require_leading: bool = True):
    r"""Liczba jako samodzielny token.

    Skąd `require_leading`: bez niego zdanie „Cena: 999 zł (x·1,2 = 96 → x = 80)”
    dostawało punkt, bo 80 pojawia się gdzieś w nawiasie — mimo że odpowiedź to 999.

    **Poprawka (etap 25).** Stara wersja brała „tekst przed pierwszym nawiasem”,
    a w odpowiedziach z LaTeX-em pierwszy nawias to `\(` na samym początku —
    cięcie wypadało po ~60 znakach i poprawny wynik („Cena przed podwyżką wynosiła
    **80 zł**”, `\boxed{80}`) był niewidoczny. W przebiegu z 11.11 dało to
    kilkadziesiąt fałszywych zer.

    Nowa reguła: najpierw szukamy **jawnego miejsca wyniku** (`\boxed{..}`,
    „odpowiedź:”, „wynik:”…). Jeśli go nie ma, dopiero wtedy porównujemy
    „przed pierwszym nawiasem **obliczeniowym**” — nawias otwierający równanie
    (`(x·1,2 = …`), a nie `\(` z LaTeX-a.
    """
    import re as _re

    dot = f"{expected:g}"
    comma = dot.replace(".", ",")
    alternatives = {dot, comma}
    if expected < 0:
        alternatives |= {dot.replace("-", "\u2212"), comma.replace("-", "\u2212")}
    # Granica PO liczbie — ta sama regula co w `static_eval.trafienie()`:
    #   `(?!\d)`            — „20” to nie „2”
    #   `(?![.,]\d*[1-9])`  — po separatorze nie może być NIEZEROWEJ cyfry:
    #                         „2,5” i „2,05” to nie „2”, ale „2.0” / „2,00”
    #                         to nadal „2”, a koniec zdania („Średnia: 5.”)
    #                         nie blokuje dopasowania.
    # Wcześniej było samo `(?![\d])`, przez co „R = 2,5 Ω” dawało punkt za „2”.
    pattern = _re.compile(
        r"(?<![\d.,])(" + "|".join(_re.escape(a) for a in sorted(alternatives, key=len, reverse=True))
        + r")(?![\d]|[.,]\d*[1-9])"
    )
    # Tolerancja liczbowa: zadanie moze dopuszczac zaokraglenie (`tol`, np. 2 zł),
    # a regex sam tego nie wie — bez tej sciezki poprawnie zaokraglona odpowiedz
    # dostawala 0. Separator tysiecy („11 576”) tez musi byc obslugiwany.
    _re_liczba = _re.compile(
        r"(?<![\d.,])(\d{1,3}(?:[ \u00a0\u202f]\d{3})+|\d+(?:[.,]\d+)?)(?!\d|[.,]\d*[1-9])")

    def _w_tolerancji(tekst: str) -> bool:
        """Czy liczba w tolerancji `tol` jest WSKAZANYM wynikiem (nie przypadkiem).

        UWAGA: to NIE moze byc "gdziekolwiek w tekscie". W `mat-procent-skladany-lata`
        wzorzec to „Kwota: 11 576 zł (… = 11576,25)” — etykieta ma poprawna kwote,
        a nawias wynik obliczenia. Audyt podmienial wlasnie ten wynik na 999 i ocena
        dalej byla 1.00, bo `_w_tolerancji` lapala kwote z etykiety. Dlatego
        sprawdzamy tylko ten fragment, ktory ewaluator i tak uwaza za wynik
        (`require_leading` juz go wybral), a nie cale `body`.
        """
        if tol <= 0:
            return False
        for m in _re_liczba.finditer(tekst):
            surowe = m.group(1)
            for sep in (" ", "\u00a0", "\u202f"):
                surowe = surowe.replace(sep, "")
            try:
                v = float(surowe.replace(",", "."))
            except ValueError:
                continue
            if abs(v - expected) <= tol:
                return True
        return False

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = text or ""
        if _is_refusal(body):
            return 0.0, "brak odpowiedzi / odmowa"
        # Wywołanie narzędzia to NIE odpowiedź. Model potrafi zwrócić
        # `{"name": "log_sum_product", "arguments": {"a": 5, "b": 2}}` na pytanie
        # „ile to log2(32)+log10(0,001)” — a `2` to argument `b`, nie wynik.
        # Bez tej bramki ewaluator brał przypadkową liczbę z JSON-a i dawał
        # pełny punkt za odpowiedź, której w ogóle nie było (fałszywy punkt
        # w `mat-logarytm`, przebieg 20261111-214702).
        if _WYWOLANIE_NARZEDZIA.search(body):
            return 0.0, "wywołanie narzędzia zamiast odpowiedzi"
        head = body
        if require_leading:
            # 1) jawne miejsce wyniku ma pierwszeństwo — model, który napisał
            #    „\boxed{80}” albo „Odpowiedź: 80”, wskazał wynik jednoznacznie
            tail = _final_answer_segment(body)
            if tail is not None:
                hit = bool(pattern.search(tail)) or _w_tolerancji(tail)
                # Wskazana konkluzja może najpierw odrzucić złą liczbę:
                # "Wynik: nie 44, lecz 43". Bierzemy pełną frazę, nie pierwszy token.
                if not hit:
                    from localbench.util import has_asserted_number as _asserted_final
                    _, final_rx, _, _ = _lazy_re_all()
                    labels = list(final_rx.finditer(body))
                    if labels:
                        phrase = _re.split(r"[;!?]|\.(?!\d)", body[labels[-1].end():].lstrip(), maxsplit=1)[0]
                        if _re.match(r"\s*(?:nie|not)\b", phrase, _re.I):
                            hit = _asserted_final(phrase, expected, tol)
                            if hit:
                                tail = phrase
                if hit:
                    head = tail
                else:
                    return 0.0, f"brak liczby {expected:g} we wskazanej odpowiedzi"
            else:
                # 2) brak jawnego wyniku — tekst przed pierwszym nawiasem OBLICZENIOWYM
                head = _before_calc_paren(body)
        hit = bool(pattern.search(head)) or _w_tolerancji(head)
        if not hit:
            return 0.0, f"brak samodzielnej liczby {expected:g} w odpowiedzi"
        # Zachowaj negację, której _final_answer_segment nie zwraca, ale nie
        # pozwól, by wcześniejsze twierdzenie ratowało negację przy końcowym wyniku.
        from localbench.util import has_asserted_number as _has_asserted, is_global_flip
        assertion_scope = body
        _, final_rx, _, _ = _lazy_re_all()
        labels = list(final_rx.finditer(body))
        if labels:
            assertion_scope = _re.split(r"[;!?]|\.(?!\d)", body[labels[-1].end():].lstrip(), maxsplit=1)[0]
        if is_global_flip(body) or not _has_asserted(assertion_scope, expected, tol):
            return 0.0, f"odrzucona liczba {expected:g} w odpowiedzi (wartość zanegowana)"
        if not _re.search(r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż]", body) and len(numbers(body)) >= 7:
            return 0.0, "ciąg liczb bez żadnej odpowiedzi — nie można przypisać wyniku"
        if need_words:
            low = body.lower()
            if not any(w.lower() in low for w in need_words):
                return 0.75, f"dobra liczba ({expected:g}), brak uzasadnienia"
        return 1.0, f"poprawnie {expected:g}"
    _ev.kind = "numeric"  # type: ignore[attr-defined]
    _ev.expected = expected  # type: ignore[attr-defined]
    _ev.tolerance = tol  # type: ignore[attr-defined]  # metadane dla TaskSpec, bez zmiany oceny
    return _ev


_SWAP_NUM = r"-?\d[\d\s]*(?:[.,]\d+)?(?:\s*/\s*\d+)?"
_SWAP_UNIT = r"(?:\s*(tysi\w*|tys\.?)\b)?"


def _check_labeled_pair(text: str, pairs: list, *, reject_incorrect: bool = False) -> str:
    """Jawnie zamienione przypisania etykieta→wartość (F0433, F0440).

    pairs: [(label_regex, value, tol)]. Zwraca 'swapped', gdy etykieta
    jawnie wiąże CUDZĄ wartość pary; 'ok', gdy etykiety zgodne albo
    niejednoznaczne; 'absent', gdy brak etykiet (decyzja należy do
    opakowanego evaluatora — nieetykietowana para w dowolnej kolejności
    pozostaje akceptowana). Spacje tysięcy ('7 600') są sklejane, a jawna
    jednostka tys. mnoży przez 1000 — obie notacje muszą łapać swapy.
    """
    found_any = False
    for i, (lab_rx, value, tol) in enumerate(pairs):
        pat = re.compile(lab_rx + r"\s*(?:=|:|,|wynosi|jest|to)?\s*(" + _SWAP_NUM + r")" + _SWAP_UNIT,
                         re.IGNORECASE)
        for m in pat.finditer(text):
            found_any = True
            got = _as_number(m.group(1).replace(" ", "").replace("\u00a0", "").replace("\t", ""))
            if got is None:
                continue
            if m.group(2):
                got *= 1000
            if abs(got - value) <= tol:
                continue
            for j, (_, other, otol) in enumerate(pairs):
                if j != i and abs(got - other) <= otol:
                    return "swapped"
            if reject_incorrect:
                return "incorrect"
    return "ok" if found_any else "absent"


def labeled_pair_guard(pairs: list, evaluator, *, reject_incorrect: bool = False):
    """Dekorator evaluatora: jawny swap etykiet daje 0 (F0433)."""
    def _ev(text, ref=""):
        status = _check_labeled_pair(text or "", pairs, reject_incorrect=reject_incorrect)
        if status == "swapped":
            return 0.0, "jawnie zamienione przypisanie etykiet do wartości"
        score, detail = evaluator(text, ref)
        if status == "incorrect":
            return min(score, 0.5), "błędny wynik przy etykiecie | " + detail
        return score, detail
    return _ev


def _has_asserted_equivalent_fraction(conclusion: str, value: float, tol: float) -> str | None:
    """Dowolny niezanegowany ułamek a/b o wartości w tol od oczekiwanej (F0429).

    Whitelisty literalne ('1/4') odrzucały równoważne ułamki zliczania
    (2/8, 99/594, 198/1326). Negacje sprawdza ten sam standard co
    has_asserted_fraction; limit 18 cyfr chroni int() przed DoS.
    Zwraca dopasowany token albo None.
    """
    from localbench.util import has_asserted_fraction
    for match in re.finditer(r'(?<![\d/+-])(\d{1,18})\s*/\s*(\d{1,18})(?![\d/])', conclusion or ''):
        num, den = int(match.group(1)), int(match.group(2))
        if den == 0:
            continue
        if abs(num / den - value) <= tol and has_asserted_fraction(conclusion, f'{num}/{den}'):
            return match.group(0)
    return None


def frac_or_dec(values: list[float], fractions: list[str] | None = None, tol: float = 5e-3):
    """Akceptuje wynik jako ułamek zapisany słownie ('1/6') albo liczbę dziesiętną."""
    import re as _re

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        from localbench.util import has_asserted_fraction, has_asserted_number, is_global_flip

        body = text or ""
        if len(body.strip()) < 2 or _is_refusal(body) or is_global_flip(body):
            return 0.0, "brak odpowiedzi / odmowa"
        # Ostatni jawny wynik zastępuje wcześniejszą wzmiankę, lecz zachowujemy
        # całą frazę negacji i ułamek (inaczej niż _final_answer_segment).
        box_rx, final_rx, _, _ = _lazy_re_all()
        boxes, labels = list(box_rx.finditer(body)), list(final_rx.finditer(body))
        if boxes and (not labels or boxes[-1].start() > labels[-1].start()):
            conclusion = boxes[-1].group(1)
        elif labels:
            tail = body[labels[-1].end():].lstrip()
            conclusion = _re.split(r"[\n;]|\.(?!\d)", tail, maxsplit=1)[0]
            conclusion = _before_calc_paren(conclusion)
        else:
            conclusion = body
        for frac in fractions or []:
            if has_asserted_fraction(conclusion, frac):
                return 1.0, f"trafiony ułamek {frac}"
        for v in values:
            hit = _has_asserted_equivalent_fraction(conclusion, v, tol * max(1.0, abs(v)))
            if hit:
                return 1.0, f"trafiony ułamek równoważny {hit}"
        found = numbers(conclusion)
        for v in values:
            if has_asserted_number(conclusion, v, tol * max(1.0, abs(v))):
                return 1.0, f"trafiona wartość {v:g}"
        return 0.0, f"oczekiwano {fractions or values}, znaleziono {found[:5]}"
    return _ev


# ------------------------------------------- macierze, wektory, zbiory wartości
_MINUS = str.maketrans({"?": "-", "?": "-", "?": "-"})


def _norm_minus(text: str) -> str:
    return (text or "").replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-")


def _as_number(token: str) -> float | None:
    """Liczba albo ułamek w postaci '7/9' / '-7/9' (modele często tak podają wyniki)."""
    token = _norm_minus(token).strip().strip("()[]{} ")
    frac = re.fullmatch(r"(-?\d+)/(\d+)", token)
    if frac:
        denom = float(frac.group(2))
        if denom == 0:
            return None
        return float(frac.group(1)) / denom
    try:
        return float(token.replace(",", "."))
    except ValueError:
        return None


def _parse_number_list(body: str) -> list[list[float]]:
    """Możliwe interpretacje listy liczb: przecinek jako separator ORAZ jako kropka dziesiętna."""
    body = _norm_minus(body).strip().strip("[](){}").strip()
    if not body:
        return []
    variants: list[list[float]] = []
    # wariant 1: każdy przecinek/średnik/spacja to separator
    for sep in (r"[,;\s]+", r"[;\s]+"):
        tokens = [t for t in re.split(sep, body) if t]
        nums: list[float] = []
        ok = True
        for tok in tokens:
            tok = tok.strip().strip(",;")
            if not tok:
                continue
            got = _as_number(tok)
            if got is None:
                ok = False
                break
            nums.append(got)
        if ok and nums and nums not in variants:
            variants.append(nums)
    # wariant 2 (dla drugiego wzorca): przecinek dziesiętny wewnątrz tokenu
    tokens = [t.strip(",;") for t in re.split(r"[;\s]+", body) if t.strip(",;")]
    nums = []
    ok = True
    for tok in tokens:
        if tok.count(",") == 1 and "." not in tok:
            tok = tok.replace(",", ".")
        elif "," in tok:
            ok = False
            break
        try:
            nums.append(float(tok))
        except ValueError:
            ok = False
            break
    if ok and nums and nums not in variants:
        variants.append(nums)
    return variants


def _seq_groups(text: str) -> list[list[list[float]]]:
    """Wyciąga osobne listy wariantów dla wewnętrznych nawiasów.

    Przykład `[[19,22],[43,50]]` daje po jednej grupie dla każdego wiersza,
    a nie jeden obiekt zachowujący całą strukturę zagnieżdżonej macierzy.
    """
    bodies = re.findall(r"\[([^\[\]]*)\]", text or "")
    if not bodies:
        bodies = [b for b in re.findall(r"\(([^()]*)\)", text or "")
                  if re.fullmatch(r"[\d\s.,;+-]+", _norm_minus(b) or "")]
    return [_parse_number_list(b) for b in bodies]


def _is_row_of_full(_values: list[float]) -> bool:  # placeholder dla czytelności filtra
    return False


def seq(expected: list[list[float]], tol: float = 1e-6):
    """Heurystyczna ocena macierzy/wektora przez listy lub liczby w tekście.

    Wzorcowa odpowiedź: ``Wynik: [[19, 22], [43, 50]]``. Dopuszcza wybrane
    formaty liczb, m.in. przecinek dziesiętny i znak minus U+2212. Jest to
    heurystyka: nie gwarantuje poprawnej konkluzji ani rozpoznania negacji;
    poprawna sekwencja w danych lub wcześniejszej próbie może dać punkt, a
    poprawna końcowa macierz po błędnej próbie może zostać pominięta.
    """
    flat = [v for row in expected for v in row]
    shape = [len(row) for row in expected]
    rows = len(expected)

    def _matches(values: list[float]) -> bool:
        return len(values) == len(flat) and all(
            abs(v - e) <= tol * max(1.0, abs(e)) for v, e in zip(values, flat)
        )

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = text or ""
        if len(body.strip()) < 2 or _is_refusal(body):
            return 0.0, "brak odpowiedzi / odmowa"
        groups = _seq_groups(body)
        parsed: list[list[float]] = []
        for variants in groups:
            for v in variants:
                if len(v) == len(flat):
                    parsed.append(v)
                elif rows > 1 and len(v) == rows and shape[0] == shape[-1] == 1:  # pragma: no cover
                    parsed.append(v)
        for cand in parsed:
            if _matches(cand):
                return 1.0, f"poprawnie {expected}"
        # odpowiedź mogła podać macierz jako kolejne listy wierszy ([[0,6,-0,7], [-0,2,0,4]])
        # W tej gałęzi bierzemy PIERWSZY komplet wierszy o właściwym kształcie;
        # dopasowaną pełną płaską listę mogliśmy jednak zaakceptować wcześniej,
        # także gdy znajduje się dalej w wyjaśnieniu.
        if rows > 1 and shape[0] == shape[-1]:
            row_lists = [v for variants in groups for v in variants
                         if len(v) == shape[0] and not _is_row_of_full(v)]
            if len(row_lists) >= rows:
                first = row_lists[:rows]
                if all(
                    all(abs(g - e) <= tol * max(1.0, abs(e)) for g, e in zip(row, want))
                    for row, want in zip(first, expected)
                ):
                    return 1.0, f"poprawnie {expected}"
                return 0.0, f"pierwsza macierz w odpowiedzi jest błędna (oczekiwano {expected})"
        # ostatnia szansa: liczby z końca odpowiedzi (np. "Wynik: 5 1 5")
        tail_nums = _tail_numbers(body)
        if _matches(tail_nums):
            return 1.0, f"poprawnie {expected}"
        return 0.0, f"nie rozpoznano poprawnych wartości (oczekiwano {expected})"

    _ev.kind = "sequence"  # type: ignore[attr-defined]
    _ev.expected_seq = expected  # type: ignore[attr-defined]
    _ev.expected_seq_flat = flat  # type: ignore[attr-defined]
    return _ev


def _tail_numbers(text: str) -> list[float]:
    """Liczby z końcowego fragmentu odpowiedzi (po '=', 'wynik', 'otrzymujemy')."""
    body = _norm_minus(text or "")
    low = body.lower()
    cut = 0
    for marker in ("wynik", "otrzymujemy", "otrzymano", "= "):
        idx = low.rfind(marker)
        if idx >= 0:
            cut = max(cut, idx + len(marker))
    tail = body[cut:]
    variants = _parse_number_list(tail)
    return variants[-1] if variants else []


def nums_all(values: list[float], tol: float = 1e-6, labels: list[list[str]] | None = None):
    """Wszystkie podane wartości muszą wystąpić w odpowiedzi (np. A, B i wspólny klucz).

    Każda brakująca wartość obniża wynik proporcjonalnie — częściowe rozwiązanie
    (np. poprawny klucz publiczny, zły wspólny sekret) nie dostaje pełnych punktów.
    """
    labels = labels or []

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = text or ""
        if len(body.strip()) < 2 or _is_refusal(body):
            return 0.0, "brak odpowiedzi / odmowa"
        found = numbers(body)
        if not re.search(r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż]", body) and len(found) >= 7:
            return 0.0, "ciąg liczb bez żadnej odpowiedzi — nie można przypisać wyniku"
        from localbench.util import has_asserted_number as _has_asserted2
        hits = [_has_asserted2(body, e, tol * max(1.0, abs(e))) for e in values]
        notes = [f"{e:g}={'ok' if h else 'NIE'}" for e, h in zip(values, hits)]
        total = len(values)
        score = sum(hits)
        if labels:
            low = body.lower()
            lab_hits = [any(w.lower() in low for w in grp) for grp in labels]
            total += len(labels)
            score += sum(lab_hits)
            notes += [f"{grp[0]}={'ok' if h else 'NIE'}" for grp, h in zip(labels, lab_hits)]
        return (score / total if total else 0.0), " | ".join(notes)

    _ev.kind = "numeric_set"  # type: ignore[attr-defined]
    _ev.expected_values = values  # type: ignore[attr-defined]
    return _ev


def seq_eval(test_code: str):
    """Odpowiedź zawiera kod (w dowolnym ogrodzeniu) uruchamiany w piaskownicy z testami."""
    from localbench.quality import _run_python

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        from localbench.util import extract_code

        src = extract_code(text or "") or ""
        if not src.strip():
            return 0.0, "brak kodu w odpowiedzi"
        ok, detail = _run_python(src, test_code)
        return (1.0 if ok else 0.0), detail[:600]

    _ev.requires_exec = True  # type: ignore[attr-defined]
    return _ev


def prob_set(values: list[float], fractions: list[str | None] | None = None,
             labels: list[list[str]] | None = None):
    """Prawdopodobieństwa/wartości: akceptuje ułamek („5/36”), liczbę (0,1389) lub procent (13,9%).

    Każda oczekiwana wartość liczona osobno — częściowe trafienie daje proporcjonalny wynik.
    """
    fractions = fractions or [None] * len(values)
    labels = labels or []

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = text or ""
        if len(body.strip()) < 2 or _is_refusal(body):
            return 0.0, "brak odpowiedzi / odmowa"
        found = numbers(body)
        if not re.search(r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż]", body) and len(found) >= 7:
            return 0.0, "ciąg liczb bez żadnej odpowiedzi — nie można przypisać wyniku"
        from localbench.util import has_asserted_number as _has_asserted3, has_asserted_fraction, is_global_flip
        if is_global_flip(body):
            return 0.0, "odwrócona konkluzja"
        # Przy jednym wyniku jawna konkluzja ma pierwszeństwo nad rachunkiem.
        # Nie robimy tego dla wielu wartości: ich konkluzje mogą być osobne.
        conclusion = body
        if len(values) == 1:
            box_rx, final_rx, _, _ = _lazy_re_all()
            boxes, final_labels = list(box_rx.finditer(body)), list(final_rx.finditer(body))
            if boxes and (not final_labels or boxes[-1].start() > final_labels[-1].start()):
                conclusion = boxes[-1].group(1)
            elif final_labels:
                tail = body[final_labels[-1].end():].lstrip()
                conclusion = _before_calc_paren(re.split(r"[\n;]|\.(?!\d)", tail, maxsplit=1)[0])
        hits, notes = [], []
        for value, frac in zip(values, fractions):
            ok = bool(frac) and has_asserted_fraction(conclusion, frac)
            via = None
            if not ok:
                via = _has_asserted_equivalent_fraction(conclusion, value, 2e-3 * max(1.0, abs(value)))
                ok = via is not None
            if not ok:
                for scale in (1.0, 100.0):
                    target = value * scale
                    if scale == 1:
                        tol = 2e-3 * max(1.0, abs(target))
                    else:
                        # Skala procentowa: „42" NIE może być uznane za „42,13%" —
                        # wcześniej tolerancja 0,5 wchłaniała każdą bliską liczbę
                        # i przypadkowe „42" dawało pełny punkt (błąd z przebiegu E2E).
                        tol = 0.1 if abs(target) >= 10 else 5e-2
                    # F0017: wartość odrzucona nie jest twierdzeniem.
                    if _has_asserted3(conclusion, target, tol):
                        ok = True
                        break
            hits.append(ok)
            notes.append(f"{via or frac or f'{value:g}'}={'ok' if ok else 'NIE'}")
        total, score = len(values), sum(hits)
        for grp in labels:
            total += 1
            ok = any(w.lower() in body.lower() for w in grp)
            score += ok
            notes.append(f"{grp[0]}={'ok' if ok else 'NIE'}")
        return (score / total if total else 0.0), " | ".join(notes)

    _ev.kind = "numeric_set"  # type: ignore[attr-defined]
    _ev.expected_values = values  # type: ignore[attr-defined]
    return _ev
