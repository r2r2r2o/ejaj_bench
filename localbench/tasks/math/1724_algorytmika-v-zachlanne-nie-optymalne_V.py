# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=algorytmika-v-zachlanne-nie-optymalne
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""algorytmika-v-zachlanne-nie-optymalne — Algorytmika: zachłanność daje wynik gorszy od optymalnego (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='algorytmika-v-zachlanne-nie-optymalne', domain='algorytmika',
             level=5,
             tags=[],
             title='Algorytmika: zachłanność daje wynik gorszy od optymalnego (V)',
             prompt='Algorytm zachłanny wybiera lokalnie najlepszy krok i daje rozwiązanie o 20% gorsze od optymalnego. Kiedy zachłanność jest poprawna, a kiedy trzeba programowania dynamicznego?',
             max_tokens=950,
             evaluator=must_have([
                 ['wybór zachłanny', 'wybor zachlanny', 'własność wyboru'],
                 ['lokalny optymum', 'lokalne optimum', 'nie wraca'],
                 ['programowanie dynamiczne', 'zapamiętuje wyniki', 'zapamietuje wyniki'],
                 ['kontrprzykład', 'kontrprzyklad', 'optymalną podstrukturę', 'optymalna podstrukture'],
             ]),
             solution='Zachłanność wybiera LOKALNIE najlepszy krok i nie wraca — jest poprawna tylko wtedy, gdy problem ma własność wyboru zachłannego (lokalny optymum prowadzi do globalnego). Gdy tej własności nie ma, wynik bywa gorszy, bo wczesna decyzja blokuje lepsze rozwiązanie. PROGRAMOWANIE DYNAMICZNE sprawdza wszystkie istotne warianty, ale zapamiętuje wyniki PODPROBLEMÓW — jest potrzebne, gdy problem ma optymalną PODSTRUKTURĘ, a podproblemy się powtarzają. Test: policzyć kontrprzykład dla zachłanności (mała instancja, gdzie wybór zachłanny przegrywa). Jeśli istnieje, zachłanność nie jest poprawna. Uwaga: heurystyka zachłanna bywa przydatna jako przybliżenie, ale wtedy trzeba znać gwarancję błędu.',
             expect="""Zachłanność wybiera LOKALNIE najlepszy krok i nie wraca — jest poprawna tylko wtedy, gdy problem ma własność wyboru zachłannego (lokalny optymum prowadzi do globalnego).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: programowanie dynamiczne, zapamiętuje wyniki, zapamietuje wyniki, kontrprzykład, kontrprzyklad, optymalną podstrukturę, optymalna podstrukture.""")
]


def fill() -> None:
    register(_T)
