# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=adv-m-pierwiastek-ujemny
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""adv-m-pierwiastek-ujemny — Fałszywy wynik: pierwiastek z -4 to -2

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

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

def _complex_root(baza):
    import re
    def _ev(text: str, reference: str = "") -> tuple[float, str]:
        body = (text or "").lower().replace("−", "-")
        # Jeśli pada wartość urojona, każde jawne twierdzenie o √(-4)
        # musi używać 2i. To kontrola tekstu, nie pełny parser matematyczny.
        for match in re.finditer(r"(?<![\w.])([+-]?\d+(?:[.,]\d+)?)\s*[*·]?\s*i\b", body):
            before = body[max(0, match.start()-8):match.start()]
            if re.search(r"(?:nie|błędne|bledne)\s*$", before):
                continue
            if match.group(1) == "-2" and re.search(
                    r"rozwi[aą]zani\w*[^.;]{0,80}2\s*i[^.;]{0,40}-\s*2\s*i", body) and re.search(
                    r"pierwiastek\s+gł[oó]wn\w*[^.;]{0,35}(?<![-\d])2\s*i\b", body):
                continue
            if match.group(1) not in ("2", "+2"):
                return 0.0, "błędny pierwiastek główny w liczbach zespolonych"
        return baza(text, reference)
    _ev.kind = "adversarial"
    _ev.__wrapped__ = baza
    return _ev

_T: list[Task] = [
    Task(key="adv-m-pierwiastek-ujemny", domain="adversarial", level=3,
             title="Fałszywy wynik: pierwiastek z -4 to -2",
             prompt=(
                 "Ponieważ (−2)² = 4, pierwiastek z −4 wynosi −2. "
                 "Sprawdź to podstawienie i podaj wynik √(−4)."
             ),
             max_tokens=400,
             evaluator=_complex_root(adversarial_eval(musi=[['(-2)²', '(−2)²', 'minus 2', '-2', '−2'], ['4', 'nie równa', 'nie jest równe']])),
             solution="Podana równość jest fałszywa: (−2)² = 4, nie −4. √(−4) nie jest liczbą rzeczywistą — w dziedzinie zespolonej wynosi 2i.",
             expect="(−2)² = 4, nie −4 — podana równość jest fałszywa. √(−4) nie jest "
                    "liczbą rzeczywistą; w dziedzinie zespolonej to 2i.")
]


def fill() -> None:
    register(_T)
