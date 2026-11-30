# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=csv-u-wielowierszowy-parse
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""csv-u-wielowierszowy-parse — CSV: ręczny parser z cudzysłowami (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="csv-u-wielowierszowy-parse", domain="csv", level=6, tags=["statyczna"],
             title="CSV: ręczny parser z cudzysłowami (ultra hard)",
             prompt=(
                 "Musisz napisać parser CSV bez biblioteki, który obsłuży: cudzysłowy w polach, "
                 "podwojony cudzysłów jako escape, znaki nowej linii w polach oraz CRLF. "
                 "Opisz algorytm krok po kroku — jakie stany musi mieć i jakie przypadki brzegowe."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ['maszyna stanów', 'maszynie stanów', 'maszyny stanów', 'state machine', 'automat stanów'],
                 ['in_quotes', 'tryb cytowany', 'flaga cytowania', 'znacznik cytowania'],
                 ['znak po znaku', 'po jednym znaku', 'iteracyj', 'pętla po znakach', 'znak po znaku'],
                 ['domknąć ostatni rekord', 'domkniecie ostatniego rekordu', 'na eof', 'koniec pliku domyka'],
                 ['normalizacj', 'zamienić crlf', 'ujednolicic końce linii', 'normalizujemy'],
                 ['niedomkni', 'niedomknięty', 'niedomkniete pole', 'brak zamknięcia'],
             ]),
             solution=(
                 "Parser to maszyna stanów ze stanem `in_quotes` (flaga trybu). Krok po kroku: "
                 "1) czytaj znak po znaku; 2) w trybie niecytowanym przecinek kończy pole, CRLF "
                 "albo LF kończy rekord, cudzysłów na początku pola włącza tryb cytowany; "
                 "3) w trybie cytowanym przecinek i nowa linia są zwykłą treścią, a podwojony "
                 "cudzysłów oznacza jeden literalny cudzysłów; 4) pojedynczy cudzysłów zamyka tryb; "
                 "5) na EOF trzeba domknąć ostatni rekord, także gdy pole było niedomknięte — "
                 "inaczej ginie ostatnia linia. CRLF normalizujemy do LF."
             ),
             expect="""Maszyna stanów in_quotes + podwojony cudzysłów + EOF domyka rekord.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: znak po znaku, po jednym znaku, iteracyj, pętla po znakach, znak po znaku, domknąć ostatni rekord, domkniecie ostatniego rekordu, na eof, koniec pliku domyka, normalizacj, zamienić crlf, ujednolicic końce linii, normalizujemy, niedomkni, niedomknięty, niedomkniete pole, brak zamkn.""")
]


def fill() -> None:
    register(_T)
