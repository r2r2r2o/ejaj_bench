"""Logika (uzupełnienie): kwantyfikatory, obwody, CNF, Sudoku, falsyfikacja, planowanie, bitwise.

Wszystkie wzorce zostały sprawdzone ręcznie i niezależnym skryptem (patrz docs/przewodnik.md).
"""
from __future__ import annotations

import re

from . import Task, register
from ._ext import kw
from ..static_eval import must_have

_T: list[Task] = []


def fill() -> None:
    register(_T)


_T += [
    Task(key="log-notacja-zbiorow", domain="logika", difficulty=2, lang="pl",
         title="Logika: kwantyfikatory i zbiory",
         prompt=("Zbiór A = {1,2,3,4,5,6}, B = {4,5,6,7,8}. Podaj A∩B, A∪B, A∖B i |A∩B|. "
                 "Format: `A∩B: {...}, A∪B: {...}, A∖B: {...}, |A∩B|: n`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _sets(t),
         expect="A∩B: {4,5,6}, A∪B: {1,2,3,4,5,6,7,8}, A∖B: {1,2,3}, |A∩B|: 3."),
    Task(key="log-obwod-bramki", domain="logika", difficulty=2, lang="pl",
         title="Logika: bramki i tożsamość Boola",
         prompt=("Czy wyrażenie (A ∧ B) ∨ (A ∧ ¬B) jest równoważne A? Odpowiedz tak/nie i uzasadnij "
                 "w jednym zdaniu prawem rozdzielności."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _bool_identity(t),
         expect="Tak: (A∧B)∨(A∧¬B) = A∧(B∨¬B) = A∧1 = A (prawo rozdzielności)."),
    Task(key="log-cnf", domain="logika", difficulty=3, lang="pl",
         title="Logika: postać CNF",
         prompt=("Zapisz w CNF formułę (A → B) ∧ (B → C). Format: `CNF: <formuła>`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _cnf(t),
         expect="CNF: (¬A ∨ B) ∧ (¬B ∨ C)."),
    Task(key="log-sudoku", domain="logika", difficulty=3, lang="pl",
         title="Logika: uzupełnij Sudoku",
         prompt=("Wiersz Sudoku ma już wpisane 1, 2, 3, 4, 5 i 6 (w dowolnych kolumnach). Ile wynosi suma "
                 "trzech brakujących cyfr w tym wierszu? Format: `Suma: <liczba>`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _sudoku(t),
         expect="Suma: 24 — brakuje 7, 8, 9 (45 − 21 = 24)."),
    Task(key="log-dowod-wprost", domain="logika", difficulty=3, lang="pl",
         title="Logika: dowód nie wprost",
         prompt=("Udowodnij nie wprost, że jeśli n² jest liczbą parzystą, to n jest parzyste. "
                 "Podaj 3 kroki: założenie przeciwne, sprzeczność, wniosek."),
         max_tokens=700,
         evaluator=kw([("założenie", ["n nieparzyst", "n jest nieparzyst", "n = 2k+1", "n=2k+1", "przypuś",
                                      "przypus"]),
                       ("kwadrat nieparzysty", ["nieparzyst", "parzyst"]),
                       ("sprzeczność", ["sprzeczno", "sprzeczn", "sprzecz"]),
                       ("wniosek", ["zatem", "więc", "wiec", "co kończy", "co konczy", "sprzeczność dowodzi"])]),
         expect="Przypuśćmy, że n jest nieparzyste: n = 2k+1, wtedy n² = 4k²+4k+1 jest nieparzyste — "
                "sprzeczność z założeniem, że n² jest parzyste. Zatem n jest parzyste."),
    Task(key="log-falsyfikacja", domain="logika", difficulty=2, lang="pl", tags=["edge"],
         title="Logika: co falsyfikuje twierdzenie",
         prompt=("Twierdzenie: „Każdy łabędź jest biały”. Który pojedynczy przykład je obala: "
                 "(a) czarny łabędź, (b) biała gęś, (c) niebieska sroka, (d) 1000 białych łabędzi? "
                 "Podaj literę i jedno zdanie uzasadnienia."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _falsify(t),
         expect="(a) czarny łabędź — jeden kontrprzykład obala twierdzenie ogólne; reszta nic nie wnosi."),
    Task(key="log-planowanie-wiezienie", domain="logika", difficulty=3, lang="pl",
         title="Logika: planowanie (3 misjonarze)",
         prompt=("Trzech misjonarzy i trzech kanibali ma przeprawić się łodzią mieszczącą 2 osoby. "
                 "Na żadnym brzegu, na którym są misjonarze, kanibale nie mogą przewyższać ich liczebnie. Ile minimalnie "
                 "przeprawień (w obie strony) potrzeba? Format: `Przeprawienia: <liczba>`."),
         max_tokens=700,
         evaluator=lambda t, _=(""): _missionaries(t),
         expect="Przeprawienia: 11 (6 w stronę docelową + 5 powrotów)."),
    Task(key="log-stoliki", domain="logika", difficulty=3, lang="pl",
         title="Logika: wnioskowanie z ograniczeń",
         prompt=("Trzy osoby siedzą przy stole w rzędzie: Anna, Bartek i Celina. Anna nie siedzi na końcu, "
                 "Celina siedzi na lewo od Bartka. Podaj kolejność od lewej do prawej (dwa rozwiązania?). "
                 "Format: `<imię>, <imię>, <imię>`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _seating(t),
         expect="Celina, Anna, Bartek — kolejność lewej do prawej (Ania nie na końcu, Celina na lewo od Bartka)."),
    Task(key="log-paradoks-stos", domain="logika", difficulty=3, lang="pl", tags=["edge"],
         title="Logika: paradoks stosu",
         prompt=("Wyjaśnij paradoks stosu (sorites) w 3 zdaniach: gdzie leży błąd rozumowania i jak nazywa "
                 "się to zjawisko?"),
         max_tokens=400,
         evaluator=must_have([["dodanie jednego ziarna", "dodanie ziarna", "dodawanie ziarna", "tolerancj"],
                              ["nieostr", "rozmyt", "fuzzy", "graniczn"],
                              ["sorites", "stos"]]),
         expect="Sorites: bezwarunkowe założenie, że dodanie jednego ziarna nigdy nie zmienia statusu stosu, prowadzi do paradoksu; predykat jest nieostry."),
    Task(key="log-planowanie-hanoi", domain="logika", difficulty=2, lang="pl",
         title="Logika: wieża Hanoi — liczba ruchów",
         prompt=("Ile minimalnie ruchów trzeba, aby przełożyć wieżę Hanoi z 3 krążkami? A dla 4 krążków? "
                 "Format: `3: X, 4: Y`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _hanoi(t),
         expect="3: 7, 4: 15 — wzór 2ⁿ − 1."),
    Task(key="log-negacja-zlozona", domain="logika", difficulty=2, lang="pl",
         title="Logika: negacja zdania złożonego",
         prompt=("Zapisz negację zdania „Pada deszcz i jest zimno” w postaci bez słowa „nie” na początku "
                 "(użyj praw de Morgana). Format: `Negacja: <zdanie>`."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _demorgan(t),
         expect="Negacja: nie pada deszcz lub nie jest zimno."),
    Task(key="log-bitowe-maska", domain="logika", difficulty=2, lang="pl",
         title="Logika bitowa: maski i przesunięcia",
         prompt=("Dla x = 0b1011 (11) podaj wyniki: x & 0b0110, x | 0b0110, x ^ 0b0110, x << 1. "
                 "Format: `and: A, or: B, xor: C, shl: D` (liczby dziesiętne)."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _bitops(t),
         expect="and: 2, or: 15, xor: 13, shl: 22."),
    Task(key="log-kod-tabela-prawdy", domain="logika", difficulty=3, lang="pl",
         title="Logika: generator tabeli prawdy (kod)",
         prompt=("Napisz `truth_table(expr)`, która dla wyrażenia w postaci ONP z operatorami and/or/not "
                 "zwraca listę wierszy (a, b, wynik) dla wszystkich kombinacji a, b. "
                 "Format zwracany: lista krotek `(bool, bool, bool)`. Zwróć kod w ```python."),
         max_tokens=900, kind="code",
         test_code="""
def _test():
    rows = truth_table(['a', 'b', 'and'])
    assert len(rows) == 4, rows
    assert all(isinstance(row, tuple) and len(row) == 3 and all(type(x) is bool for x in row) for row in rows), rows
    assert sorted(rows) == [(False, False, False), (False, True, False), (True, False, False), (True, True, True)], rows
    rows2 = truth_table(['a', 'not', 'b', 'or'])
    assert len(rows2) == 4 and all(isinstance(row, tuple) and len(row) == 3 and all(type(x) is bool for x in row) for row in rows2), rows2
    assert sorted(rows2) == [(False, False, True), (False, True, True), (True, False, False), (True, True, True)], rows2
    print('PASS')

_test()
""",
         solution="""
def truth_table(expr):
    rows = []
    for a in (False, True):
        for b in (False, True):
            stack = []
            for tok in expr:
                if tok in ('a', 'b'):
                    stack.append(a if tok == 'a' else b)
                elif tok == 'and':
                    y, x = stack.pop(), stack.pop()
                    stack.append(x and y)
                elif tok == 'or':
                    y, x = stack.pop(), stack.pop()
                    stack.append(x or y)
                elif tok == 'not':
                    stack.append(not stack.pop())
            rows.append((a, b, bool(stack[0])))
    return rows
"""),
]


# ------------------------------------------------------------------ pomocnicze
def _nums_in(text: str) -> list[float]:
    from ..util import numbers

    return numbers(text or "")


_INTS = re.compile(r"\d+")


def _int_set(text: str) -> set[int]:
    return {int(x) for x in _INTS.findall(text or "")}


def _sets(text: str) -> tuple[float, str]:
    """Każda etykieta ma własne, jawnie ograniczone pole zbioru."""
    body = text or ""
    checks = [(r"(?<![|\w])A\s*∩\s*B(?!\s*\|)", {4, 5, 6}, "A∩B"),
              (r"A\s*∪\s*B", set(range(1, 9)), "A∪B"),
              (r"A\s*[∖\\-]\s*B", {1, 2, 3}, "A∖B")]
    hits, notes = 0, []
    for label, want, name in checks:
        m = re.search(label + r"\s*[:=]\s*\{([^{}]*)\}", body, re.I)
        content = m.group(1) if m else ""
        valid = bool(m and re.fullmatch(r"\s*\d+(?:\s*[,;]\s*\d+)*\s*", content))
        ok = bool(valid and _int_set(content) == want)
        hits += ok
        notes.append(f"{name}={'ok' if ok else 'NIE'}")
    m = re.search(r"\|\s*A\s*∩\s*B\s*\|\s*[:=]\s*(\d+)(?!\d)", body, re.I)
    card = bool(m and int(m.group(1)) == 3)
    return (hits + card) / 4, " | ".join(notes) + f" | |A∩B|={'ok' if card else 'NIE'}"


def _cnf(text: str) -> tuple[float, str]:
    """Sprawdza dwie klauzule i spójnik między nimi, z dopuszczeniem przemienności."""
    body = (text or "").lower()
    m = re.search(r"(?:cnf\s*[:=]\s*)?\(([^()]*)\)\s*(∧|&|\band\b)\s*\(([^()]*)\)", body)
    if not m:
        return 0.0, "wymagana koniunkcja dwóch klauzul CNF"
    clauses = []
    for part in (m.group(1), m.group(3)):
        literals = re.split(r"\s*(?:∨|\||\bor\b)\s*", part.strip())
        parsed = []
        for lit in literals:
            lm = re.fullmatch(r"\s*(¬|~|!|not\s+)?\s*([abc])\s*", lit)
            if not lm:
                return 0.0, "niepoprawny literał lub spójnik klauzuli"
            parsed.append((bool(lm.group(1)), lm.group(2)))
        clauses.append(frozenset(parsed))
    expected = {frozenset({(True, "a"), (False, "b")}), frozenset({(True, "b"), (False, "c")})}
    ok = set(clauses) == expected
    return (1.0, "poprawna koniunkcja klauzul") if ok else (0.0, "błędne klauzule CNF")


def _sudoku(text: str) -> tuple[float, str]:
    from ..util import numbers

    found = numbers(text or "")
    for v in found:
        if abs(v - 24) < 1e-9:
            return 1.0, "poprawnie 24 (45 − 21)"
    return 0.0, f"oczekiwano 24, znaleziono {found[:5]}"


def _falsify(text: str) -> tuple[float, str]:
    low = (text or "").lower()
    if len(low.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    chosen_b = bool(re.search(r"(odpowied[źz]\s*:?\s*\(?b\)?|\(b\)|^\s*b\)|\bb\)\s*—)", low))
    is_a = bool(re.search(r"(odpowied[źz]\s*:?\s*\(?a\)?|\(a\)|^\s*a\)|\ba\)\s*—)", low)) \
        or "czarny łabęd" in low or "czarny labedz" in low
    if is_a and not chosen_b:
        return 1.0, "poprawnie: czarny łabędź jako kontrprzykład"
    return 0.0, "wskazano zły przykład — twierdzenie ogólne obala tylko kontrprzykład (czarny łabędź)"


def _missionaries(text: str) -> tuple[float, str]:
    from ..util import numbers

    found = numbers(text or "")
    for v in found:
        if abs(v - 11) < 1e-9:
            return 1.0, "poprawnie 11 przeprawień"
    return 0.0, f"oczekiwano 11, znaleziono {found[:5]}"


def _seating(text: str) -> tuple[float, str]:
    low = (text or "").lower()
    if len(low.strip()) < 5:
        return 0.0, "pusta odpowiedź"
    order = [w for w in ("celina", "anna", "ania", "bartek") if w in low]
    idx = {w: low.find(w) for w in order}
    if not all(name in low for name in ("celina", "bartek")) or not ("anna" in low or "ania" in low):
        return 0.0, "brak którejś z osób"
    if idx.get("celina", 1 << 30) < idx.get("bartek", -1) and (
            idx.get("celina", 1 << 30) < idx.get("anna", idx.get("ania", 1 << 30))
            < idx.get("bartek", -1)):
        return 1.0, "poprawnie: Celina, Anna, Bartek"
    return 0.0, "zła kolejność (wymagane: Celina, Anna, Bartek)"


def _hanoi(text: str) -> tuple[float, str]:
    body = text or ""
    pairs = {(int(a), int(b)) for a, b in re.findall(r"(?<!\d)([34])\s*[:→=]\s*(\d+)(?!\d|\s*\^)", body)}
    has7, has15 = (3, 7) in pairs, (4, 15) in pairs
    return (0.5 * has7 + 0.5 * has15), f"3->7 {'ok' if has7 else 'NIE'} | 4->15 {'ok' if has15 else 'NIE'}"


def _demorgan(text: str) -> tuple[float, str]:
    low = (text or "").lower()
    if len(low.strip()) < 5:
        return 0.0, "pusta odpowiedź"
    first_ok = "nie pada" in low or "nie pada deszcz" in low or "brak deszczu" in low or "nie deszcz" in low
    second_ok = "nie jest zimno" in low or "nie jest zimno" in low or "brak zimna" in low
    joined = " lub " in low or " albo " in low or "∨" in low
    if first_ok and second_ok and joined:
        return 1.0, "poprawnie: nie pada deszcz lub nie jest zimno"
    if first_ok and second_ok and (" i " in low):
        return 0.0, "użyto koniunkcji zamiast alternatywy (prawo de Morgana)"
    return 0.0, "niepoprawna negacja"


def _bitops(text: str) -> tuple[float, str]:
    want = {"and": 2, "or": 15, "xor": 13, "shl": 22}
    hits, notes = 0, []
    for label, value in want.items():
        matches = list(re.finditer(rf"(?<![\w]){label}\s*[:=]\s*([+-]?\d+)(?![\d]|[.,]\d)", text or "", re.I))
        ok = bool(matches and int(matches[-1].group(1)) == value)
        hits += ok
        notes.append(f"{label}={'ok' if ok else 'NIE'}")
    return hits / 4, " | ".join(notes)


def _bool_identity(text: str) -> tuple[float, str]:
    """Ocena tożsamości Boola: musi paść 'tak' (jako słowo), prawo i uzasadnienie."""
    body = text or ""
    low = body.lower()
    if len(low.strip()) < 5:
        return 0.0, "pusta odpowiedź"
    if re.search(r"^\s*nie\b", low):
        return 0.0, "błędna odpowiedź: wyrażenie jest równoważne A"
    yes = re.search(r"\btak\b", low) is not None
    law = any(w in low for w in ("rozdzieln", "wyłącz", "wylacz", "b ∨ ¬b", "b or not b", "b lub nie b",
                                 "tożsamoś", "tozsamos", "prawa bool", "algebra bool"))
    why = any(w in low for w in ("tautolog", "zawsze prawd", "zawsze true", "= a", "≡ a", "równoważ", "rownowaz"))
    score = 0.34 * yes + 0.33 * law + 0.33 * why
    return round(score, 2), f"tak={'ok' if yes else 'NIE'} | prawo={'ok' if law else 'NIE'} | uzasadnienie={'ok' if why else 'NIE'}"
