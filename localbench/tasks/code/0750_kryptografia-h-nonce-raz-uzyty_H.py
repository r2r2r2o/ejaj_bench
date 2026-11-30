# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kryptografia-h-nonce-raz-uzyty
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
"""kryptografia-h-nonce-raz-uzyty — Kryptografia: nonce użyty dwa razy (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='kryptografia-h-nonce-raz-uzyty', domain='kryptografia', level=4, tags=["edge"],
             title='Kryptografia: nonce użyty dwa razy (H)',
             prompt='W trybie GCM ten sam nonce użyto dla dwóch różnych wiadomości tym samym kluczem. Co się stanie i dlaczego to gorsze niż w trybie CBC?',
             max_tokens=900,
             evaluator=must_have([
                 ['trybie gcm', 'w gcm', 'gcm nonce', 'keystream'],
                 ['xor', 'różnicę', 'roznice', 'różnica', 'xoruja'],
                 ['tag', 'uwierzytelnien', 'podrobion', 'fałszyw', 'falszyw'],
                 ['nie wolno', 'nigdy', 'zakaz', 'bezwzgledn', 'bezwzględn'],
             ]),
             solution='W GCM szyfrowanie to strumień: kolejne bloki powstają przez XOR tekstu z KEESTREAMEM zależnym od klucza i NONCE. Powtórzenie nonce daje TEN SAM keystream, więc XOR obu szyfrogramów równa się XOR obu tekstów jawnych — atakujący odzyskuje różnicę i przy znajomości jednej wiadomości od razu drugą. To nie wszystko: w GCM nonce wchodzi do obliczenia TAG-u uwierzytelniającego, więc powtórzenie umożliwia podrobienie tagu (istnieje znany atak odzyskujący klucz uwierzytelniania H). W CBC ten sam IV daje „tylko” ujawnienie, że identyczne prefiksy są identyczne, i nie łamie integralności. Dlatego w GCM zasada jest BEZWZGLĘDNA: nonce nigdy nie może się powtórzyć w obrębie jednego klucza. Nonce nie musi być tajny — musi być JEDNORAZOWY; tajny jest klucz.',
             expect='Ten sam keystream → XOR szyfrogramów ujawnia różnicę tekstów; tag można podrobić. Nonce w GCM nigdy nie może się powtórzyć przy tym samym kluczu.')
]


def fill() -> None:
    register(_T)
