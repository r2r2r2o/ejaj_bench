# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-v-iv-wielokrotny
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
"""crypto-v-iv-wielokrotny — Kryptografia: ten sam wektor inicjujący (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key='crypto-v-iv-wielokrotny', domain='kryptografia',
             level=5,
             tags=[],
             title='Kryptografia: ten sam wektor inicjujący (V)',
             prompt='Szyfrowanie w trybie CBC z losowym kluczem, ale stałym wektorem inicjującym. Szyfrogram wygląda dobrze, a mimo to ujawnia wzorce. Co i dlaczego?',
             max_tokens=950,
             # F0464: CBC to blok E(IV⊕P) — nieliniowość szyfru blokowego,
             # więc XOR szyfrogramów NIE daje XOR jawnych (to własność
             # strumieni/CTR, nie CBC). Strażnik zbija takie twierdzenie.
             evaluator=reject_specific_claim(must_have([
                 ['iv', 'wektor inicjuj', 'wektor inicj'],
                 ['identyczn', 'powtarz', 'ten sam'],
                 ['wspóln', 'wspoln', 'prefiks', 'równe bloki', 'rowne bloki', 'ten sam pocz', 'zaczynają się'],
                 ['unikaln', 'nowy iv', 'za każdym', 'za kazdym'],
             # Wzorce strażnika BEZ diakrytyków: body jest foldowane, wzorce nie.
             ]), ['xor szyfrogramow', 'roznica szyfrogramow',
                 'roznice blokow jawnych', 'skraca', 'skroc', 'iv sie znosi']),
             solution='W trybie CBC pierwszy blok szyfrogramu to E(klucz, IV ⊕ P1). Przy STAŁYM IV i tym samym pierwszym bloku jawnym dostajemy IDENTYCZNY pierwszy blok szyfrogramu — a jeśli dwa komunikaty zaczynają się od tego samego prefiksu, widać WSPÓLNY PREFIKS wprost, bo równe bloki początkowe szyfrują się tak samo. UWAGA: odwrotnie niż przy ponownym użyciu klucza strumieniowego, z XOR dwóch szyfrogramów CBC nie da się odczytać XOR bloków jawnych — szyfr blokowy E niszczy taką liniowość, IV „się” nigdzie nie skraca. IV nie jest tajny — musi być LOSOWY i UNIKALNY dla każdego szyfrowania, żeby ten sam jawny tekst dawał inny szyfrogram. Reguła: nowy losowy IV za każdym razem, dołączony do szyfrogramu jawnie.',
             expect="""W trybie CBC pierwszy blok szyfrogramu to E(klucz, IV ⊕ P1).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: identyczn, powtarz, ten sam, wspóln, wspoln, prefiks, równe bloki, rowne bloki, ten sam pocz, zaczynają się, unikaln, nowy iv, za każdym, za kazdym.""")
]


def fill() -> None:
    register(_T)
