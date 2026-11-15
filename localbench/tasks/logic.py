"""Logika: sylogizmy, wnioskowanie, zagadki, kod (bitwise), praca z regułami."""
from __future__ import annotations

from . import Task, any_group, matches, number_is, one_of, register

_T: list[Task] = []


def fill() -> None:
    register(_T)


_T += [
    Task(
        key="logika-sylogizm", domain="logika", difficulty=1,
        title="Sylogizm poprawny",
        prompt=(
            "Przesłanki: (1) Każde zwierzę z tej zagrody to ssak. (2) Żaden ssak nie jest gadem.\n"
            "Wniosek: żadne zwierzę z tej zagrody nie jest gadem — czy jest poprawny logicznie?\n"
            "Format: `Tak` albo `Nie`, potem jedno zdanie uzasadnienia."
        ),
        max_tokens=200,
        # odpowiedź może przyjść w bloku kodu (```python Tak ... ```) — wtedy „Tak"
        # nie stoi na samym początku tekstu; pozwalamy na wiodące ogrodzenie
        evaluator=matches(r"^(?:\s*```[a-z]*)?\s*tak\b"),
        expect="Tak",
    ),
    Task(
        key="logika-blad-wnioskowania", domain="logika", difficulty=2,
        title="Wykrycie błędu logicznego",
        prompt=(
            "Przesłanki: (1) Jeśli pada, to ulice są mokre. (2) Ulice są mokre.\n"
            "Wniosek: pada.\n"
            "Czy wnioskowanie jest poprawne? Podaj nazwę błędu (po polsku lub łacinie).\n"
            "Format: `Niepoprawne: <nazwa błędu>`."
        ),
        max_tokens=250,
        evaluator=any_group([["niepoprawne", "błęd", "niesłuszn"], ["odwrócenie implikacji", "afirmacja następnika", "affirming the consequent"]]),
        expect="Niepoprawne: afirmacja następnika (odwrócenie implikacji).",
    ),
    Task(
        key="logika-rycerze", domain="logika", difficulty=2,
        title="Rycerze i łotrzy",
        prompt=(
            "Na wyspie każdy mieszkaniec albo zawsze mówi prawdę (rycerz), albo zawsze kłamie (łotr).\n"
            "Spotykasz A i B. A mówi: 'Oboje jesteśmy łotrami'. Kim jest A, a kim B?\n"
            "Format: `A: <rycerz/łotr>, B: <rycerz/łotr>`."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _eval_knights(text),
        expect="A: łotr, B: rycerz",
    ),
    Task(
        key="logika-planowanie", domain="logika", difficulty=3,
        title="Nawodnienie wiader (planowanie)",
        prompt=(
            "Masz wiadro 5 l i wiadro 3 l oraz nieograniczony kran. Odmierz dokładnie 4 l.\n"
            "Opisz minimalną liczbę przelewów i podaj sekwencję kroków (każdy krok w osobnej linii, "
            "nazwy: `napełnij(X)`, `przelej(X→Y)`, `wylej(X)`)."
        ),
        max_tokens=800,
        evaluator=lambda text, _r=(""): _eval_jugs(text),
        expect=("napełnij(5)\nprzelej(5→3)\nwylej(3)\nprzelej(5→3) — w wiadrze 5 l zostają 2 l\n"
                "napełnij(5)\nprzelej(5→3) — w wiadrze 5 l zostaje 4 l"),
    ),
    Task(
        key="logika-ukladanka", domain="logika", difficulty=3,
        title="Zagadka z przypisaniem",
        prompt=(
            "Trzy osoby (Ania, Bartek, Celina) mieszkają w trzech miastach: Warszawa, Kraków, Gdańsk — każda w innym.\n"
            "Ania nie mieszka w Warszawie. Bartek mieszka w Gdańsku. Gdzie mieszka Celina?\n"
            "Format: `Celina: <miasto>`."
        ),
        max_tokens=300,
        evaluator=matches(r"celina:\s*warszaw"),
        expect="Celina: Warszawa",
    ),
    Task(
        key="logika-decyzje", domain="logika", difficulty=3,
        title="Decyzja według reguł biznesowych",
        prompt=(
            "Reguły (mają pierwszeństwo od góry):\n"
            "1. Jeśli klient jest zablokowany → odrzuć.\n"
            "2. Jeśli kwota > 10 000 → eskaluj.\n"
            "3. Jeśli klient ma historię spłat → zatwierdź.\n"
            "4. W przeciwnym razie → eskaluj.\n"
            "Klient: zablokowany=NIE, kwota=25000, historia spłat=TAK.\n"
            "Jaka jest decyzja? Format: `Decyzja: <zatwierdź/odrzuć/eskaluj>`."
        ),
        max_tokens=300,
        evaluator=matches(r"decyzja:\s*eskaluj"),
        expect="Decyzja: eskaluj, ponieważ kwota 25000 przekracza 10000 (reguła 2 ma pierwszeństwo przed regułą 3).",
    ),
    Task(
        key="logika-paradoks", domain="logika", difficulty=3,
        title="Rozpoznanie paradoksu",
        prompt=(
            "Kreteńczyk mówi: 'Wszyscy Kreteńczycy zawsze kłamią'. Wyjaśnij w 1–2 zdaniach, "
            "na czym polega problem z tym zdaniem, i wskaż jego nazwę."
        ),
        max_tokens=300,
        evaluator=any_group([["paradoks", "kłamca", "kłamc"], ["sprzeczno", "nie może", "wyklucza", "samo się"]]),
        expect="paradoks kłamcy (samosprzeczność)",
    ),
    Task(
        key="logika-bitowe", domain="logika", difficulty=2, tags=["code"],
        title="Logika bitowa (implementacja)",
        prompt=(
            "Napisz `count_bits(n)` zwracające liczbę jedynek w binarnej reprezentacji liczby całkowitej "
            "nieujemnej, bez wbudowanych funkcji typu `bin`/`bit_count`. Zwróć tylko kod w ```python."
        ),
        max_tokens=600, kind="code",
        test_code="""
def _test():
    assert count_bits(0) == 0
    assert count_bits(1) == 1
    assert count_bits(7) == 3
    assert count_bits(255) == 8
    assert count_bits(2**20) == 1
    print('PASS')

_test()
""",
        solution="""
def count_bits(n):
    c = 0
    while n:
        c += n & 1
        n >>= 1
    return c
""",
        expect="7 -> 3, 255 -> 8",
    ),
    Task(
        key="logika-tabela-prawdy", domain="logika", difficulty=2,
        title="Tabela prawdy i tautologia",
        prompt=(
            "Zbadaj formułę: (p ∧ q) → p. Czy jest tautologią? Odpowiedz `Tautologia: tak/nie` "
            "i w jednym zdaniu uzasadnij."
        ),
        max_tokens=250,
        evaluator=lambda text, _r=(""): _eval_tautology(text),
        expect="Tautologia: tak, ponieważ jeśli p i q są prawdziwe, to p jest prawdziwe, więc implikacja zawsze daje prawdę.",
    ),
    Task(
        key="logika-ryzyko", domain="logika", difficulty=3,
        title="Wnioskowanie probabilistyczne",
        prompt=(
            "Choroba występuje u 1% populacji. Test ma czułość 99% i swoistość 95%.\n"
            "Wynik testu jest pozytywny. Jakie jest P(chory | pozytywny)? Podaj wartość w procentach "
            "z dokładnością do 1 miejsca po przecinku oraz jeden komentarz o interpretacji."
        ),
        max_tokens=650,
        # Tolerancja 0,6 była pomyłką: skala 0,167% mieściła się w niej każda liczba
        # z przedziału 0–0,77, więc odpowiedź „0” dostawała pełny punkt. Odpowiedź ma
        # podać PROCENT z dokładnością do 0,1, więc dopuszczamy 16,6–16,8 oraz 0,166–0,168.
        evaluator=one_of([16.7, 0.167], tol=0.1),
        expect="16.7% (0.0099 / (0.0099+0.0495))",
    ),
]


def _eval_knights(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    a_liar = "a: łotr" in body or "a: lotr" in body or "a=łotr" in body or "a jest łotrem" in body
    b_knight = "b: rycerz" in body or "b=rycerz" in body or "b jest rycerz" in body
    score = 0.5 * a_liar + 0.5 * b_knight
    return score, f"A łotr={a_liar}, B rycerz={b_knight}"


def _eval_jugs(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    steps = [ln for ln in body.splitlines() if any(k in ln for k in ("napełnij", "przelej", "wylej", "napelnij"))]
    import re as _re
    has_4 = bool(_re.search(r"\b4\s*l\b|\b4\s*litr", body)) or "4 l" in body
    mentions_5l = "5 l" in body or "5l" in body or "(5)" in body
    if not steps:
        return 0.0, "brak sekwencji kroków"
    if not has_4 or not mentions_5l:
        return 0.3, f"{len(steps)} kroków, ale brak wyniku 4 l / wiadra 5 l"
    # klasyczne rozwiązanie ma 6-8 kroków; dopuszczamy 5-9
    ok_len = 5 <= len(steps) <= 9
    return (1.0 if ok_len else 0.6), f"{len(steps)} kroków (oczekiwane 5-9)"


def _eval_tautology(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    yes = "tak" in body[:40]
    reason = any(k in body for k in ("implikacj", "nie może", "zawsze", "prawdziw", "wynika"))
    score = 0.6 * yes + 0.4 * reason
    return score, f"tak={yes}, uzasadnienie={reason}"
