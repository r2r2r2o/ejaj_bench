# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fiz-h-masa-a-ciezar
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
"""fiz-h-masa-a-ciezar — Fizyka: „ważę 70 kg” — a na Księżycu? (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fiz-h-masa-a-ciezar", domain="fizyka",
             level=4, tags=["edge"],
             title="Fizyka: „ważę 70 kg” — a na Księżycu? (H)",
             prompt=(
                 "Kosmonauta o masie 70 kg staje na wadze łazienkowej na Księżycu, gdzie "
                 "przyspieszenie grawitacyjne to około 1,6 m/s². Student twierdzi, że waga "
                 "pokaże 112 kg, bo „siła się zmniejszyła, a kilogramy to siła”. Co jest "
                 "nie tak w tym rozumowaniu i co naprawdę pokaże waga sprężynowa, a co "
                 "waga szalkowa?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["112 n", "112 niuton", "112", "około 112", "okolo 112"],
                 ["kilogram", "kg", "masa"],
                 ["niuton", "n)", " ciężar", " ciezar"],
                 ["11,4", "11.4", "11,43", "około 11", "okolo 11"],
                 ["niezmienn", "nie ulega zmianie", "taka sama", "tyle samo", "nie zmienia"],
             ]),
             solution=(
                 "Waga łazienkowa (sprężynowa) mierzy SIŁĘ nacisku i przelicza ją na kilogramy "
                 "przy założeniu ziemskiego przyspieszenia. Na Księżycu nacisk wynosi "
                 "F = m · g = 70 · 1,6 = 112 N, a nie 112 kg — to dwie różne jednostki. Waga "
                 "wyskalowana po ziemsku pokaże 112 / 9,81 ≈ 11,4 „kg”, czyli jedną szóstą "
                 "zwykłego wskazania. MASA kosmonauty wynosi nadal 70 kg i NIE ULEGA ZMIANIE — "
                 "to miara ilości materii (bezwładności), a nie siły. Ciężar to siła i wyraża "
                 "się w NIUTONACH; kilogram to jednostka masy, nie ciężaru, mimo że potocznie "
                 "mówimy „ważę 70 kg”. Waga SZALKOWA z odważnikami pokaże poprawnie 70 kg "
                 "także na Księżycu, bo porównuje masy po obu stronach — siła działająca na "
                 "obie szalki zmniejsza się tyle samo i się skraca. Stąd wniosek: przy zmianie "
                 "grawitacji masy się nie zmieniają, ciężary — tak; waga sprężynowa mierzy "
                 "ciężar i dlatego trzeba ją przeskalować, a waga szalkowa mierzy masę i nie "
                 "trzeba."
             ),
             expect="""Ciężar 112 N na Księżycu; masa 70 kg bez zmian; waga sprężynowa pokaże ~11,4 kg, szalkowa 70 kg.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: niezmienn, nie ulega zmianie, taka sama, tyle samo, nie zmienia.""")
]


def fill() -> None:
    register(_T)
