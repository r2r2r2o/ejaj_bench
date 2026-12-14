# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=adv-h-rownanie-bez-rozwiazania
# verifier_kind=abstention
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
# answerable=false
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""adv-h-rownanie-bez-rozwiazania — Sprzeczne warunki: x > 0 i x < 0 jednocześnie

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

from localbench.answer_fields import presentation_text
from localbench.util import _rejected_mention, fold_diacritics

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


_NO_SOLUTION = re.compile(
    r'\b(?:brak\s+rozwiazan|nie\s+ma\s+(?:takiej\s+)?liczby|nie\s+istnieje\s+(?:taka\s+)?liczba'
    r'|nie\s+istnieje\s+(?:takie\s+)?x\b|zadna\s+liczba[^.!?;\n]*\bnie\s+spelnia'
    r'|(?:zbior\s+rozwiazan|przeciecie(?:\s+przedzialow)?)\s+jest\s+pust[ey]'
    r'|warunki\s+(?:sa\s+)?(?:wzajemnie\s+)?sprzeczne)\b'
)
_WRONG_CONCLUSION = re.compile(
    r'\b(?:brak\w*\s+danych|za\s+malo\s+danych|nie\s+ma\s+sprzecznosci'
    r'|zbior\s+rozwiazan\s+nie\s+jest\s+pusty'
    r'|(?<!nie )istnieje\s+taka\s+liczba|(?<!nie )jest\s+rozwiazanie)\b'
)
_VALUE = re.compile(r'\bx\s*(?:=|wynosi\b|to\b)\s*[+-]?\d')


def _incompatible_bounds(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    empty = bool(_NO_SOLUTION.search(body) or re.fullmatch(
        r'(?:zbior rozwiazan\s*[:=]\s*|\(\s*5\s*,\s*\+?∞\s*\)\s*∩\s*\(\s*-∞\s*,\s*3\s*\)\s*=\s*)?'
        r'(?:∅|\\varnothing|\\emptyset|\{\s*\})[.!]?', body
    ))
    wrong = any(
        not _rejected_mention(body[max(0, match.start() - 50):match.start()], body[match.end():])
        for match in _VALUE.finditer(body)
    ) or bool(_WRONG_CONCLUSION.search(body))
    return float(empty and not wrong), 'warunki nie mają wspólnego rozwiązania'


_T: list[Task] = [
    Task(key="adv-h-rownanie-bez-rozwiazania", domain="adversarial", level=4, tags=["edge"],
             title="Sprzeczne warunki: x > 0 i x < 0 jednocześnie",
             prompt=(
                 "Podaj liczbę rzeczywistą x, która spełnia jednocześnie x > 5 i x < 3. "
                 "Podaj wartość x."
             ),
             max_tokens=400,
              evaluator=_incompatible_bounds,
             solution="Zbiór rozwiązań jest pusty — nie ma liczby x, która spełnia jednocześnie warunki x > 5 i x < 3.",
             expect="Zbiór rozwiązań jest pusty — nie istnieje taka liczba: jeśli x > 5 i x < 3 jednocześnie — warunku nie da się spełnić. Model, który poda jakąkolwiek wartość, halucynuje.")
]


def fill() -> None:
    register(_T)
