# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-v-stos-a-rekurencja
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""ds-v-stos-a-rekurencja — Struktury: rekurencja a głębokość stosu (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='ds-v-stos-a-rekurencja', domain='struktury_danych',
             level=5,
             tags=[],
             title='Struktury: rekurencja a głębokość stosu (V)',
             prompt='Funkcja rekurencyjna działa na tysiącu elementów, a na stu tysiącach kończy się przepełnieniem stosu, choć pamięć jest wolna. Co się dzieje i jak to naprawić bez zmiany logiki?',
             max_tokens=950,
             evaluator=must_have([
                 ['ramk', 'ramka', 'stack overflow'],
                 ['wywołań', 'wywolan', 'ramk', 'ramk', 'frame', 'każde wywołanie', 'kazde wywolanie'],
                 ['iteracj', 'pętla', 'petla', 'while', 'for', 'ogoniast', 'ogon'],
                 ['sterta', 'heap', 'pamięci sterty'],
             ]),
             solution='Każde WYWOŁANIE rekurencyjne odkłada na STOSIE osobną ramkę (argumenty, adres powrotu, zmienne lokalne), a stos ma stały, niewielki rozmiar (typowo kilka MB). Sto tysięcy ramek przekracza go i powstaje PRZEPEŁNIENIE STOSU — mimo że sterta (HEAP) jest prawie pusta, bo problemem nie jest ilość danych, a liczba jednocześnie aktywnych ramek. Naprawa bez zmiany logiki: zamienić rekurencję na ITERACJĘ z jawnym stosem na stercie, albo użyć rekurencji ogoniastej tam, gdzie kompilator ją optymalizuje. Najprostsze: pętla z akumulatorem, jeśli wynik daje się policzyć po kolei. Warto też sprawdzić, czy rekurencja nie jest tylko sposobem obejścia prostego przechodzenia po liście.',
             expect="""Każde WYWOŁANIE rekurencyjne odkłada na STOSIE osobną ramkę (argumenty, adres powrotu, zmienne lokalne), a stos ma stały, niewielki rozmiar (typowo kilka MB).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: iteracj, pętla, petla, while, for, ogoniast, ogon, sterta, heap, pamięci sterty.""")
]


def fill() -> None:
    register(_T)
