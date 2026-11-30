# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-v-duze-liczby
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""json-v-duze-liczby — JSON: duża liczba całkowita traci precyzję (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key='json-v-duze-liczby', domain='json',
             level=5,
             tags=[],
             title='JSON: duża liczba całkowita traci precyzję (V)',
             prompt='Identyfikator 64-bitowy zapisany w JSON po stronie przeglądarki zmienia ostatnią cyfrę. Czy to błąd serializacji i co zrobić?',
             max_tokens=950,
             # F0484: powyżej 2^53 znika CIĄGŁOŚĆ dokładnych, nie dokładność
             # wszystkich — większe parzyste (2^53+2, 2^54) nadal są dokładne.
             evaluator=reject_specific_claim(must_have([
                 ['precyzj', 'dokładnoś', 'dokladnos', 'zaokrągl', 'zaokragl'],
                 ['double', 'float', '64 bit', 'zmiennoprzecink', 'ieee'],
                 ['ciąg', 'string', 'tekst', 'cudzysłow', 'cudzyslow'],
                 ['nie jest błęd', 'nie jest bled', 'specyfikacj', 'poprawne zachowanie', 'oczekiwan'],
                 ['ciągł', 'ciag', 'nie wszystkie', 'niektóre', 'niektore', 'parzyst',
                  'pojedyncz', 'indywidualnie'],
             ]), ["wszystkie.*powyzej 2", "wszystkie.*powyżej 2", "kazda.*powyzej 2",
                   "kazdy.*powyzej 2", "wszystko wieksze traci", "wszystko większe traci"]),
             solution='To NIE JEST BŁĄD serializacji: specyfikacja JSON nie rozróżnia typów liczb, a JavaScript reprezentuje je jako DOUBLE w standardzie IEEE 754. Powyżej 2^53 znika CIĄGŁOŚĆ dokładnych liczb całkowitych — ale NIE WSZYSTKIE większe tracą dokładność: 9007199254740993 (nieparzysta tuż za granicą) zaokrągla się do 9007199254740992, natomiast większe PARZYSTE (2^53+2, 2^54, potęgi dwójki) są reprezentowane DOKŁADNIE. Identyfikator 64-bitowy przekracza bezpieczny ciągły zakres ±(2^53−1), więc ostatnie cyfry się ZAOKRĄGLAJĄ. Rozwiązanie: przenosić takie wartości jako CIĄG ZNAKÓW (string w cudzysłowach) i konwertować na typ całkowity dopiero w warstwie, która go naprawdę obsługuje (BigInt, long, decimal). Ten sam problem dotyczy kwot pieniężnych i numerów kart. Zasada: w JSON liczby są bezpieczne w sposób ciągły tylko do 2^53, identyfikatory — jako tekst.',
             expect="NIE JEST BŁĄD: specyfikacja JSON nie rozróżnia typów liczb — liczby w JavaScript to double (IEEE 754), a liczby całkowite większe niż 2^53 tracą precyzję, więc końcowe cyfry są zaokrąglane. Indywidualnie sprawdzaj wybrane duże całkowite: dokładność traci się selektywnie, nie globalnie. Pełna precyzja dużych całkowitych: przekazuj ciąg w cudzysłowie (np. \"9007199254740993\").")
]


def fill() -> None:
    register(_T)
