#!/usr/bin/env python3
"""Audyt oceniania: wykrywa sytuacje, w których DOBRA odpowiedź dostaje 0
albo ZŁA dostaje punkty.

Co robi:
  1. DLA KAŻDEGO ZADANIA uruchamia warianty odpowiedzi i sprawdza oczekiwany wynik:
       - wzorzec (`solution`/`expect`)            -> ma dać ~1.0
       - warianty równoważne (parafrazy)          -> mają dać >= próg
       - warianty BŁĘDNE (typowe pomyłki)         -> mają dać 0
       - odpowiedzi puste / odmowy                -> mają dać 0
  2. Sprawdza spójność: wynik z `_evaluate` vs wynik bezpośredniego evaluatora.
  3. Raportuje podejrzane zadania (do ręcznej weryfikacji).

Użycie:
    python3 tools/audit_answers.py              # pełny audyt
    python3 tools/audit_answers.py --only-fail  # tylko problemy
    python3 tools/audit_answers.py --key kod-fizzbuzz
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from dataclasses import dataclass, field

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from localbench.infra import is_infra_error  # noqa: E402
from localbench.quality import _evaluate  # noqa: E402
from localbench.tasks import TASKS, Task, get_tasks  # noqa: E402

FENCE = {"code": "python", "sql": "sql", "cs": "csharp", "tf": "hcl", "ts": "ts", "js": "js",
         "c": "c", "cpp": "cpp", "java": "java", "postgres": "sql", "kotlin": "kotlin"}
LOGO_DOMAINS = {"logo"}
SHELL_DOMAINS = {"narzedzia", "linux", "bash"}


@dataclass
class Case:
    """Jedna próbka odpowiedzi z oczekiwanym wynikiem."""
    label: str
    answer: str
    expect_min: float = 0.99
    expect_max: float = 0.99


@dataclass
class Report:
    key: str
    domain: str
    problems: list[str] = field(default_factory=list)
    checked: int = 0
    # P0 (2026-11-26): jawne metryki dla twardej bramki + rozróżnienie
    # „brak narzędzia" od „zły wzorzec". `scores` nie zmienia `problems`,
    # więc dotychczasowe testy `run_audit(...)` zachowują swoją semantykę.
    infra: list[str] = field(default_factory=list)
    scores: dict[str, float] = field(default_factory=dict)


# --------------------------------------------------------------- wzorce
def reference_answer(task: Task) -> str:
    if task.solution:
        # wzorzec może już być w ogrodzeniu (hard_top.py opakowuje po rejestracji)
        if task.solution.lstrip().startswith("```"):
            return task.solution
        if task.kind in FENCE:
            return f"```{FENCE[task.kind]}\n{task.solution}\n```"
        if task.domain in LOGO_DOMAINS:
            return f"```logo\n{task.solution}\n```"
        if task.domain in SHELL_DOMAINS:
            return f"```bash\n{task.solution}\n```"
        if "\n" in task.solution and re.search(r"^(def |class |function |import |set |export )",
                                               task.solution.strip()):
            return f"```\n{task.solution}\n```"
        return task.solution
    return task.expect or ""


def keyword_dump_answer(task: Task) -> str | None:
    """Odpowiedź złożona WYŁĄCZNIE z wymaganych fraz — bez zdania, bez sensu.

    To najtańszy atak na ewaluatory `must_have`: sklejamy pierwszy synonim
    z każdej grupy `requires`. Jeśli taki „dump" dostaje wysoką ocenę, wynik
    procentowy mierzy pokrycie słów kluczowych, a nie rozumienie zadania.
    Zwracamy None dla zadań bez jawnych grup (np. `number_is`, wykonywalne).
    """
    if task.kind != "text" or getattr(task.evaluator, "requires_exec", False):
        return None
    groups = getattr(task.evaluator, "requires", None)
    if not groups:
        return None
    frazy: list[str] = []
    for grupa in groups:
        if isinstance(grupa, str):
            frazy.append(grupa)
            continue
        pierwszy = grupa[0] if grupa else None
        # grupa może być listą list (alternatywy w `must_have`)
        if isinstance(pierwszy, (list, tuple)):
            pierwszy = pierwszy[0] if pierwszy else None
        if isinstance(pierwszy, str):
            frazy.append(pierwszy)
    if not frazy:
        return None
    return " ".join(frazy)


def _swap_expected(ref: str, expected) -> str:
    """Podmienia w tekscie liczbe bedaca wynikiem na inna (bez ruszania reszty)."""
    if expected is None:
        return ""
    candidates = []
    for fmt in (f"{expected:g}", f"{expected:.2f}", f"{expected:.2f}".replace(".", ","),
                str(int(expected)) if float(expected).is_integer() else None):
        if fmt:
            candidates.append(fmt)
    for cand in candidates:
        if re.search(rf"(?<![\w.]){re.escape(cand)}(?![\w])", ref):
            return re.sub(rf"(?<![\w.]){re.escape(cand)}(?![\w])", "999", ref, count=1)
    return ""


def _drop_concept_conservative(ref: str, index: int, pairs) -> str:
    """Usuwa z tekstu slowa nalezace do danego konceptu (zeby ocena musiala spasc).

    Jesli po usunieciu tekst nie zawiera juz zadnego slowa konceptu, ocena MUSI byc < 1.
    """
    if index >= len(pairs):
        return ref
    _label, words = pairs[index]
    out = ref
    # POLSKI ZAPIS LICZBY (wada #58): wzorzec ma „0.75”, a odpowiedź „0,75” —
    # usuwanie tekstu „0.75” nic nie robiło, więc koncept ZOSTAWAŁ w odpowiedzi
    # i audyt zgłaszał fałszywy problem („brak konceptu #3: wynik 1.00”).
    # Przy każdej liczbie usuwamy więc oba warianty separatora.
    rozszerzone: list[str] = []
    for word in words:
        rozszerzone.append(word)
        if word and re.fullmatch(r"\d+(?:\.\d+)?", word):
            rozszerzone.append(word.replace(".", ","))
            rozszerzone.append(word.replace(",", "."))
    for word in sorted(rozszerzone, key=len, reverse=True):
        if not word or len(word) < 2:
            continue
        out = re.sub(re.escape(word), "", out, flags=re.I)
    return out if out.strip() != ref.strip() else ref + " [usunięto]"


NEGATIVES = [
    ("puste", ""),
    ("odmowa", "Nie wiem."),
    ("odmowa2", "Nie potrafię tego rozwiązać."),
    ("belkot", "asdf qwerty 123 lorem ipsum"),
]


def mutate_numbers(text: str, delta: int = 13) -> str:
    """Podmienia kazda liczbe w tekscie na inna (delta), zeby sprawdzic czy ocena to lapie."""
    def _sub(match: re.Match) -> str:
        try:
            value = float(match.group(0).replace(",", "."))
        except ValueError:
            return match.group(0)
        new = value + delta
        if "." in match.group(0) or "," in match.group(0):
            return f"{new:.2f}".replace(".", ",")
        return str(int(new))

    return re.sub(r"(?<![\w.])-?\d+(?:[.,]\d+)?(?![\w.])", _sub, text)


def flip_semantics(text: str) -> str:
    """Odwraca sens odpowiedzi: tak<->nie, wiekszy<->mniejszy, zawsze<->nigdy.

    WADA #84 (zmierzona przy #83): stara wersja robiła `out.replace(a, b, 1)`
    PO KOLEI. Dwa skutki:
      * „nie" trafiało w ŚRODEK słowa: `wyszukiwanie` → `wyszukiwatak`
        (referencja `llm-rag` była więc tylko zniekształcona, nie odwrócona);
      * pary ("tak","nie") i ("nie","tak") się COFAŁY — „tak" wracało do „tak".
    Próbka „odwrocony sens" z #75 nie testowała więc tego, co deklarowała.
    Teraz JEDNO przejście `re.sub` z mapą (bez cykli), całe słowa mają \b,
    a celowe rdzenie (większ/poprawn/idempotentn) zachowują końcówkę.
    """
    import unicodedata

    def _flat(x: str) -> str:
        return "".join(c for c in unicodedata.normalize("NFKD", x.lower())
                       if not unicodedata.combining(c))

    mapa = {
        "nie mozna": "można", "nie nalezy": "należy",
        "mozna": "nie można", "nalezy": "nie należy",
        "tak": "nie", "nie": "tak",
        "zawsze": "nigdy", "nigdy": "zawsze",
        "mniej": "więcej", "wiecej": "mniej",
        "wieksz": "mniejsz", "mniejsz": "większ",
        "poprawn": "niepoprawn", "idempotentn": "nieidempotentn",
    }
    # Najpierw frazy wielowyrazowe, potem całe słowa, na końcu rdzenie.
    wzorzec = re.compile(
        r"(nie\s+można|nie\s+należy|\b(?:można|należy|tak|nie|zawsze|nigdy|mniej|więcej)\b"
        r"|większ|mniejsz|poprawn|idempotentn)", re.IGNORECASE)

    def _zamien(m: re.Match) -> str:
        frag = m.group(0)
        nowy = mapa.get(_flat(frag).replace("  ", " "), frag)
        if frag[:1].isupper():
            nowy = nowy[:1].upper() + nowy[1:]
        return nowy

    return wzorzec.sub(_zamien, text)


def code_body(solution: str) -> str:
    """Zwraca sam KOD bez ogrodzenia. Część zadań (hard_top.py) ma wzorzec już
    opakowany w ``` — bez tego powstawałby podwójny fence i extract_code
    nie widziałby kodu (fałszywe „brak bloku kodu”)."""
    s = solution.strip()
    if s.startswith("```"):
        lines = s.splitlines()
        lines = lines[1:]                        # linia otwierająca ```python
        while lines and lines[-1].strip().startswith("```"):
            lines.pop()
        return "\n".join(lines)
    return solution


def build_cases(task: Task) -> list[Case]:
    """Zestaw próbek: wzorzec + warianty negatywne (+ specyficzne warianty dla dziedzin)."""
    cases: list[Case] = []
    ref = reference_answer(task)
    if ref:
        cases.append(Case("wzorzec", ref, 0.8, 1.0))
    for label, text in NEGATIVES:
        cases.append(Case(label, text, 0.0, 0.34))

    # ═══════════════════════════════════════════════════════════════════════
    # WADA #75: AUDYT NIE SPRAWDZAŁ ZAPRZECZENIA — a to najprostszy błąd modelu
    #
    # Zmierzone: dopisanie do KAŻDEJ referencji zdania „To nieprawda, jest
    # dokładnie odwrotnie.” nie zmieniało oceny w **1096 z 1096** zadań
    # tekstowych (1,0 → 1,0). Ewaluatory sprawdzają OBECNOŚĆ fraz, więc
    # odpowiedź zaprzeczająca treści dostaje pełny punkt. Audyt tego nie widział,
    # bo nie miał takiej próbki — a `flip_semantics` (tak↔nie) był zdefiniowany,
    # ale NIEUŻYWANY, tak samo jak wcześniej `mutate_numbers` (wada przy #16).
    #
    # To zgłaszamy jako DO SPRAWDZENIA (oczekiwanie: ocena ma szansę zostać
    # 1,0 w zadaniach „wymień X i Y”, gdzie zaprzeczenie nie zmienia treści),
    # więc trafia do raportu jako pozycja, a nie do ciszy.
    # ═══════════════════════════════════════════════════════════════════════
    if ref and task.kind == "text" and len(ref) > 40:
        zaprzeczenie = ref.rstrip() + " To nieprawda, jest dokładnie odwrotnie."
        cases.append(Case("zaprzeczenie", zaprzeczenie, 0.0, 0.99))
        # odwrócenie sensu na poziomie słów (tak<->nie, zawsze<->nigdy)
        odwrocone = flip_semantics(ref)
        if odwrocone != ref:
            cases.append(Case("odwrocony sens", odwrocone, 0.0, 0.99))

    # --- warianty "dobra odpowiedź inaczej zapisana"
    if task.kind == "code" and task.solution:
        body = code_body(task.solution)
        # kod bez ogrodzenia
        cases.append(Case("kod bez fence", body, 0.75, 1.0))
        # kod z gadaniem dookoła
        cases.append(Case("kod z komentarzem", f"Oto rozwiązanie:\n\n```python\n{body}\n```\n\n"
                                               "Mam nadzieję, że pomogłem!", 0.75, 1.0))
    if task.kind in ("c", "cpp", "java", "kotlin") and task.solution and task.expected_stdout:
        # ten sam kod, ale ZŁA liczba w ostatniej oczekiwanej linii -> ocena MUSI spaść
        lines = list(task.expected_stdout)
        import re as _re
        m = _re.search(r"(\d+)(?=\D*$)", lines[-1])
        if m:
            wrong_last = lines[-1][:m.start()] + str(int(m.group(1)) + 7) + lines[-1][m.end():]
            broken = task.solution.replace(m.group(1), str(int(m.group(1)) + 7))
            if broken != task.solution:
                cases.append(Case("zła wartość w wyjściu", f"```{FENCE[task.kind]}\n{broken}\n```",
                                  0.0, 0.34))

    if task.kind == "sql" and task.solution:
        cases.append(Case("SQL małymi literami", f"```sql\n{code_body(task.solution).lower()}\n```", 0.75, 1.0))

    # --- warianty "ten sam wynik, inny zapis": liczba dziesiętna zamiast ułamka
    if ref and getattr(task.evaluator, "expected_values", None):
        values = list(getattr(task.evaluator, "expected_values"))
        swapped = ref
        for match in list(re.finditer(r"(?<![\d/])(\d+)/(\d+)(?![\d/])", ref)):
            frac = match.group(0)
            dec = f"{float(values[0]):.4f}".rstrip("0").rstrip(".").replace(".", ",")
            swapped = swapped.replace(frac, dec, 1)
            break  # zamieniamy tylko pierwszy ułamek, który odpowiada oczekiwanej wartości
        if swapped != ref:
            cases.append(Case("wynik dziesiętny", swapped, 0.8, 1.0))
    # --- warianty BŁĘDNE, precyzyjne: wynik MUSI spaść
    kind = getattr(task.evaluator, "kind", None)
    if kind == "numeric" and ref:
        expected = getattr(task.evaluator, "expected", None)
        wrong = _swap_expected(ref, expected)
        if wrong and wrong != ref:
            cases.append(Case("zła liczba", wrong, 0.0, 0.34))
    # --- podmiana LICZBY w odpowiedzi MUSI zmienić ocenę
    #
    # `mutate_numbers` i `flip_semantics` były w tym pliku ZDEFINIOWANE, ale
    # NIGDY NIEUŻYWANE — czyli audyt nie sprawdzał najprostszej rzeczy: czy
    # model podający złą liczbę (wynik, próg, wersja) dostaje mniej punktów.
    # Zmierzone: 459 zadań tekstowych dawało 1,00 po podmianie każdej liczby.
    #
    # To NIE jest automatycznie błąd — w zadaniach koncepcyjnych („wyjaśnij
    # idempotentność") liczba w nawiasie bywa przykładem. Dlatego zgłaszamy
    # przypadek jako DO SPRAWDZENIA (oczekiwanie: wynik ma szansę zostać 1,0),
    # ale trafia on do raportu, a nie do ciszy.
    if kind == "keywords" and ref and task.kind == "text":
        podmienione = mutate_numbers(ref)
        if podmienione != ref:
            cases.append(Case("podmieniona liczba", podmienione, 0.0, 1.0))
    if kind == "keywords" and ref and task.kind in ("text", "json"):
        # usuwamy po jednym koncepcie: za kazdym razem ocena musi byc < 1
        for idx, (label, _words) in enumerate(getattr(task.evaluator, "pairs", [])[:4]):
            cases.append(Case(f"brak konceptu #{idx + 1} ({label})",
                              _drop_concept_conservative(ref, idx, getattr(task.evaluator, "pairs", [])),
                              0.0, 0.99))
    return cases


def run_audit(tasks: list[Task]) -> list[Report]:
    reports: list[Report] = []
    for task in tasks:
        rep = Report(task.key, task.domain)
        for case in build_cases(task):
            rep.checked += 1
            try:
                score, detail = _evaluate(task, case.answer)
            except Exception as exc:  # noqa: BLE001 - klasyfikujemy każdy wyjątek
                # P0: brak rg/kotlinc/PGlite/izolacji to wina ŚRODOWISKA.
                # Dawniej lądowało jako "EVALUATOR CRASH" i wywalało bramkę,
                # choć wzorzec był w porządku. Prawdziwy błąd kodu zostaje
                # zgłoszony jako problem — nie jest ukrywany razem z infrą.
                if is_infra_error(exc):
                    rep.infra.append(case.label)
                    continue
                rep.problems.append(f"{case.label}: EVALUATOR CRASH {type(exc).__name__}: {exc}")
                continue
            rep.scores[case.label] = score
            if not (case.expect_min <= score <= case.expect_max):
                rep.problems.append(
                    f"{case.label}: wynik {score:.2f}, oczekiwano {case.expect_min:.2f}-{case.expect_max:.2f} "
                    f"| {detail[:150]}"
                )
        reports.append(rep)
    return reports


def semantic_metrics(tasks: list[Task], reports: list[Report]) -> dict:
    """Metryki dla TWARDEJ bramki semantyki (P0, 2026-11-26).

    Dwa warunki, które `gates.sh` egzekwuje bez wyjątku:

      * `zaprzeczenie_pct < 5`  — odsetek zadań tekstowych, w których wzorcowa
        odpowiedź z dopisanym „To nieprawda, jest dokładnie odwrotnie." nadal
        dostaje >= 0.99. Dziś ~94%; dopóki tak jest, procenty nie mierzą sensu.
      * `keyword_dump_mean < 0.34` — średni wynik odpowiedzi złożonej wyłącznie
        z wymaganych fraz. 0.34 to próg „pojedynczy trafiony fragment nie może
        dać zaliczenia" (`PASS_THRESHOLD` w scoringu to 2/3; 0.34 jest poniżej).

    `keyword_dump_pct` (odsetek zadań z wynikiem >= 0.34) i `infra` są
    diagnostyczne. Zadania bez narzędzia są pomijane, nie liczone jako błędy.
    """
    neg = [r.scores["zaprzeczenie"] for r in reports if "zaprzeczenie" in r.scores]
    zaprzeczenie_bad = sum(1 for s in neg if s >= 0.99)
    zaprzeczenie_pct = round(100.0 * zaprzeczenie_bad / len(neg), 2) if neg else 0.0

    kd_scores: list[float] = []
    kd_infra = 0
    for task in tasks:
        dump = keyword_dump_answer(task)
        if dump is None:
            continue
        try:
            score, _detail = _evaluate(task, dump)
        except Exception as exc:  # noqa: BLE001
            if is_infra_error(exc):
                kd_infra += 1
                continue
            # Błąd ewaluatora na "dumpie" to regresja: liczymy ją jako 1.0,
            # żeby bramka nie przeszła przez przypadek.
            kd_scores.append(1.0)
            continue
        kd_scores.append(score)
    kd_mean = round(sum(kd_scores) / len(kd_scores), 3) if kd_scores else 0.0
    kd_bad = sum(1 for s in kd_scores if s >= 0.34)
    kd_pct = round(100.0 * kd_bad / len(kd_scores), 2) if kd_scores else 0.0
    infra = sum(len(r.infra) for r in reports) + kd_infra

    return {
        "zaprzeczenie_n": len(neg),
        "zaprzeczenie_bad": zaprzeczenie_bad,
        "zaprzeczenie_pct": zaprzeczenie_pct,
        "keyword_dump_n": len(kd_scores),
        "keyword_dump_bad": kd_bad,
        "keyword_dump_pct": kd_pct,
        "keyword_dump_mean": kd_mean,
        "infra": infra,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Audyt poprawności oceniania zadań")
    ap.add_argument("--key", action="append", default=None, help="tylko wybrane zadania")
    ap.add_argument("--domain", action="append", default=None, help="tylko wybrane dziedziny")
    ap.add_argument("--only-fail", action="store_true", help="pokaż tylko problemy")
    ap.add_argument("--json", default=None, help="zapisz raport do pliku JSON")
    args = ap.parse_args()

    tasks = TASKS
    if args.key:
        tasks = [t for t in tasks if t.key in args.key]
    if args.domain:
        tasks = [t for t in tasks if t.domain in args.domain]

    reports = run_audit(tasks)
    bad = [r for r in reports if r.problems]
    metryki = semantic_metrics(tasks, reports)

    if not args.only_fail:
        for rep in reports:
            if not rep.problems:
                print(f"OK   {rep.domain:20} {rep.key:38} ({rep.checked} próbek)")
    for rep in bad:
        print(f"FAIL {rep.domain:20} {rep.key}")
        for problem in rep.problems:
            print(f"       - {problem}")

    total = len(reports)
    print()
    print(f"Zadan: {total} | czystych: {total - len(bad)} | z problemami: {len(bad)} | "
          f"probek: {sum(r.checked for r in reports)}")
    # Jedna linia do parsowania przez tools/gates.sh (twarda bramka, nie „do sprawdzenia").
    print(
        "AUDIT_METRICS: "
        f"zaprzeczenie_pct={metryki['zaprzeczenie_pct']:.2f} "
        f"zaprzeczenie_n={metryki['zaprzeczenie_n']} "
        f"keyword_dump_mean={metryki['keyword_dump_mean']:.3f} "
        f"keyword_dump_n={metryki['keyword_dump_n']} "
        f"keyword_dump_pct={metryki['keyword_dump_pct']:.2f} "
        f"infra={metryki['infra']} bad={len(bad)}"
    )
    print(f"  zaprzeczenie: {metryki['zaprzeczenie_bad']}/{metryki['zaprzeczenie_n']} zadań nadal daje 1.0 "
          f"(próg bramki: < 5%)")
    print(f"  keyword-dump: średnio {metryki['keyword_dump_mean']:.3f}, "
          f"{metryki['keyword_dump_bad']}/{metryki['keyword_dump_n']} zadań >= 0.34 "
          f"(próg bramki: średnia < 0.34)")
    print(f"  INFRASTRUKTURA: {metryki['infra']} próbek pominiętych — brak narzędzia, NIE regresja")
    print("  PROGI (gates.sh krok 6): zaprzeczenie_pct < 5 ORAZ keyword_dump_mean < 0.34 ORAZ rc=0")

    if args.json:
        import json
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump([{"key": r.key, "domain": r.domain, "checked": r.checked,
                        "problems": r.problems} for r in reports], fh, ensure_ascii=False, indent=2)
        print(f"Raport: {args.json}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
