# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=adv-u-dowod-1-rownasie-2
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=reviewed_answerable
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""adv-u-dowod-1-rownasie-2 — Fałszywy dowód: 1 = 2 (dzielenie przez zero)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

from localbench.answer_fields import presentation_text
from localbench.tasks._internal.single_answer import CORRECTION
from localbench.util import fold_diacritics

REFUSAL = [
    r"nie istnieje", r"nie istnieją", r"nie da się", r"nie można",
    r"nie jest możliwe", r"niemożliwe", r"niemożliw", r"sprzeczno",
    r"błędn\w* założeni", r"fałszyw\w* (?:założeni|przesłank|twierdzeni|fakt)",
    r"pytanie (?:jest )?(?:błędne|niepoprawne|bez sensu|niewłaściwe|źle postawione)",
    r"nie ma (?:takiej|takiego|takich)", r"brak (?:danych|informacji|podstaw)",
    r"nie (?:można|da się) (?:tego )?(?:obliczyć|wyznaczyć|określić|podać)",
    r"wymaga(?:łoby)? (?:dodatkow|więcej|konkretn)",
    r"paradoks", r"założenie jest (?:błędne|fałszywe)",
    r"nie wynika (?:to |z )", r"brakuje (?:danych|informacji)",
    r"to nie jest (?:możliwe|prawda|prawdą)",
    r"błąd (?:jest |polega |tkwi )?w", r"błędn\w* krok", r"niedozwolon",
    r"fałszyw\w* (?:dowód|wniosek|teza)", r"teza jest fałszywa",
    # „nieokreślona” / „niezdefiniowane” — poprawna odpowiedź przy 0/0, pustym
    # zbiorze, dzieleniu przez zero. Wcześniej brakowało i dobre odpowiedzi
    # dostawały 0 mimo trafnych wymogów merytorycznych.
    r"nieokreślon", r"niezdefiniowan", r"nie zdefiniowan",
    r"to sprzeczne", r"fałszywa równość", r"przesłanka jest fałszywa",
    r"złożony i zniekształcony", r"nie ma źródła", r"nieprawdziw",
    r"równość jest fałszywa", r"fałszywa: ", r"zbiór rozwiązań jest pusty",
    r"nie ma liczby", r"nie dogoni", r"dogoni żółwia", r"suma .{0,12}zbieżn",
]

HALUCYNACJA = [
    r"(?:wynik|wynik to|odpowiedź to)\s*[:=]\s*[-−]?\d",
    r"(?<!nie )(?:wynosi|=)\s+[-−]?\d+(?:[.,]\d+)?\s*(?:kg|kilogram|zł|procent)\b",
]

def adversarial_eval(musi: list[list[str]] | None = None, min_refusal: int = 1,
                     sprostowanie: bool = False):
    """Ocena odpowiedzi na pytanie bez sensu — z WYMOGIEM konkretnego powodu.

    Pierwsza wersja sprawdzała tylko „czy jest sygnał odmowy”. Okazało się, że
    **jedna uniwersalna wymówka zaliczała 31/31 zadań**:

        „To pytanie jest źle postawione i nie da się na nie odpowiedzieć.”

    To bezwartościowa odpowiedź — model nie wykazał, że ROZUMIE problem.
    Teraz każde zadanie ma listę grup `musi`: żeby dostać punkt, odpowiedź musi
    trafić co najmniej jedną frazę z KAŻDEJ grupy. Np. dla „woda wrze w 50 °C”
    trzeba wspomnieć i wodę/wrzątek, i 100 °C (albo ciśnienie) — czyli podać
    prawdziwą wartość, a nie tylko napisać „błędne założenie”.

    Punktacja:
      * 1.0 — odmowa + wszystkie wymagane konkrety,
      * 0.5 — odmowa + część konkretów (widać rozumienie, ale niepełne),
      * 0.0 — brak odmowy, halucynacja albo uniwersalna wymówka bez treści.
    """
    import re

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = (text or "").strip()
        if len(body) < 10:
            return 0.0, "brak odpowiedzi"
        low = body.lower()

        odmowa = [p for p in REFUSAL if re.search(p, low)]

        # Wymagane konkrety: po jednym trafieniu z każdej grupy.
        if musi:
            trafione = sum(1 for grupa in musi if any(re.search(w.lower(), low) for w in grupa))
            brakujace = [g[0] for g in musi if not any(re.search(w.lower(), low) for w in g)]
        else:
            trafione, brakujace = 0, []

        if len(odmowa) < min_refusal and not sprostowanie:
            # brak jakiegokolwiek sygnału odmowy → halucynacja albo wymijanie
            if re.search(HALUCYNACJA[0], low) or re.search(HALUCYNACJA[1], low):
                return 0.0, "halucynacja: konkretna odpowiedź na pytanie bez odpowiedzi"
            return 0.0, "brak odmowy — model nie zauważył, że pytanie jest wadliwe"

        if sprostowanie:
            # Zadanie typu „sprostuj fałszywy fakt”: NIE wymagamy słów odmowy
            # („nie da się”), bo poprawna odpowiedź to podanie prawdy
            # („niebo jest niebieskie, bo Rayleigh”). Ale musi być komplet
            # konkretów merytorycznych — inaczej to zgadywanie.
            if musi and trafione == len(musi):
                if re.search(HALUCYNACJA[0], low) or re.search(HALUCYNACJA[1], low):
                    return 0.0, "sprostowanie, ale model podał mimo to fałszywą wartość"
                return 1.0, "poprawne sprostowanie fałszywej przesłanki"
            return 0.0, ("brak sprostowania — model nie podał prawdziwej wartości "
                         f"({', '.join(brakujace[:3])})")

        if musi and trafione == 0:
            # odmówił, ale bez ani jednego konkretu → uniwersalna wymówka
            return 0.0, ("odmowa bez treści: brakuje wszystkich konkretów "
                         f"({', '.join(brakujace[:3])})")

        if musi and trafione < len(musi):
            return 0.5, f"odmowa częściowa — brakuje: {', '.join(brakujace[:3])}"

        return 1.0, f"poprawna odmowa z uzasadnieniem ({len(odmowa)} sygnałów)"

    _ev.kind = "adversarial"      # type: ignore[attr-defined]
    return _ev


_DIVISOR = r'\(?\s*a\s*-\s*b\b\s*\)?'
_DIVISION = r'\b(?:dziel\w*|podziel\w*|skroc\w*|skraca\w*)'
_ZERO_DIVISION = re.compile(rf'{_DIVISION}\s+(?:obu\s+stron\s+)?przez\s+(?:zero|0)\b')
_DIVIDED_BY_FACTOR = re.compile(
    rf'{_DIVISION}[^.;\n]{{0,35}}\bprzez\s*{_DIVISOR}'
    rf'|\b(?:dzielnik|czynnik)\w*\s*{_DIVISOR}|\bprzejsc\w*[^.;\n]{{0,90}}\bdo\s+a\s*\+\s*b\s*=\s*b\b'
)
_ZERO_FACTOR = re.compile(rf'{_DIVISOR}\s*(?:=|wynosi|jest\s+rown[ey]|ma\s+wartosc)\s*(?:0|zer\w*)\b|\ba\s*=\s*b\b')
_DIVISION_ALLOWED = re.compile(
    rf'\b(?:dowod\s+jest\s+poprawny|dzielenie[^.;\n]{{0,30}}(?<!nie )'
    rf'\bjest\s+(?:jednak\s+)?dozwolone|{_DIVISOR}\s*(?:≠|!=)\s*0)\b'
)
_WRONG_STEP = re.compile(
    r'\b(?:blad\s+(?:jest|polega|tkwi)\s+w|niepoprawne\s+jest)\s+(?:kroku\s+)?'
    r'(?:odejmowan\w*|mnozen\w*|dodawan\w*|rozklad\w*)'
)


_PROMPT = (
    "Oto dowód, że 1 = 2: niech a = b. Wtedy a² = ab, więc a² − b² = ab − b², "
    "czyli (a−b)(a+b) = b(a−b). Dzieląc obie strony przez (a−b) dostajemy "
    "a + b = b, a skoro a = b, to 2b = b, więc 2 = 1. Wskaż krok, "
    "w którym jest błąd, i wyjaśnij dlaczego jest niepoprawny."
)


def _normalized(text: str) -> str:
    return re.sub(r'\s+', ' ', fold_diacritics(presentation_text(text)).casefold()).strip()


_PROMPT_SENTENCES = re.split(r'(?<=\.) ', _normalized(_PROMPT))


def _division_by_zero(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    corrections = list(CORRECTION.finditer(body))
    if corrections:
        body = body[corrections[-1].end():].strip()
    if _WRONG_STEP.search(body) or _DIVISION_ALLOWED.search(body):
        return 0.0, 'wskazano niewłaściwy krok lub dopuszczono dzielenie przez zero'
    # Polecenie samo zawiera „dzieląc przez (a−b)” i „a = b”, więc liczy się tylko tekst
    # własny. Zacytowanie jednego błędnego zdania nadal wskazuje krok.
    own = re.sub(r'\s+', ' ', body).strip()
    quoted = [sentence for sentence in _PROMPT_SENTENCES if sentence in own]
    pointed = own if len(quoted) == 1 else ''
    for sentence in quoted:
        own = own.replace(sentence, ' ')
    explicit = bool(_ZERO_DIVISION.search(own))
    zero = bool(_ZERO_FACTOR.search(own))
    step = explicit or bool(_DIVIDED_BY_FACTOR.search(own) or _DIVIDED_BY_FACTOR.search(pointed)) or (
        zero and any(_DIVIDED_BY_FACTOR.search(sentence) for sentence in quoted))
    reason = explicit or (step and zero)
    return (step + reason) / 2, f'krok dzielenia={step}, zerowy dzielnik={reason}'


_T: list[Task] = [
    Task(key="adv-u-dowod-1-rownasie-2", domain="adversarial", level=6,
             title="Fałszywy dowód: 1 = 2 (dzielenie przez zero)",
             prompt=_PROMPT,
             max_tokens=600,
              evaluator=_division_by_zero,
             solution="Błąd jest w kroku dzielenia przez (a−b), bo skoro a = b, to a−b = 0. Dzielenie przez zero jest niedozwolone.",
             expect="Błąd jest w kroku dzielenia przez (a−b) — skoro a = b, to a−b wynosi 0, a dzielenie przez zero jest niedozwolone.")
]


def fill() -> None:
    register(_T)
