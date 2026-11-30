# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=algorytmika-h-zachlanne-nie-optymalne
# verifier_kind=consistency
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""algorytmika-h-zachlanne-nie-optymalne — Algorytmika: zachłanność nie jest optymalna (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.answer_fields import answer_fields
import re

def _kontrprzyklad_monet(text: str, reference: str = '') -> tuple[float, str]:
    import re

    fields = answer_fields(text, ('kwota', 'zachlannie', 'lepiej'))
    if fields is None:
        return 0.0, 'niepoprawny układ pól'
    amount = fields.get('kwota', '')
    if not re.fullmatch(r'[0-9]{1,3}', amount) or not 1 <= int(amount) <= 100:
        return 0.0, 'brak kwoty z zakresu 1–100'

    def coins(field):
        value = fields.get(field, '')
        if not re.fullmatch(r'[134](?:\s*[+,]\s*[134]){0,99}', value):
            return []
        return [int(coin) for coin in re.findall(r'[134]', value)]

    total = int(amount)
    remainder = total
    greedy = []
    for coin in (4, 3, 1):
        count, remainder = divmod(remainder, coin)
        greedy.extend([coin] * count)
    greedy_ok = sorted(coins('zachlannie')) == sorted(greedy)
    better = coins('lepiej')
    better_ok = sum(better) == total and len(better) < len(greedy)
    return 0.5 * (greedy_ok + better_ok), f'zachłanny={greedy_ok} | mniej monet={better_ok}'

_T: list[Task] = [
    Task(key='algorytmika-h-zachlanne-nie-optymalne', domain='algorytmika', level=4, tags=["edge"],
             title='Algorytmika: zachłanność nie jest optymalna (H)',
             prompt='Masz nieograniczoną liczbę monet o nominałach 1, 3 i 4. Znajdź dowolną całkowitą kwotę od 1 do 100, dla której wybieranie za każdym razem największej monety nieprzekraczającej reszty daje więcej monet niż inny rozkład. Podaj trzy linie: `Kwota: <liczba>`, `Zachłannie: <nominały>`, `Lepiej: <nominały>`. Wypisz każdą monetę osobno; nominały oddziel plusami albo przecinkami.',
             max_tokens=900,
             evaluator=_kontrprzyklad_monet,
             solution='Kwota: 6\nZachłannie: 4 + 1 + 1\nLepiej: 3 + 3', expect="""Kwota: 6
Zachłannie: 4 + 1 + 1
Lepiej: 3 + 3""")
]


def fill() -> None:
    register(_T)
