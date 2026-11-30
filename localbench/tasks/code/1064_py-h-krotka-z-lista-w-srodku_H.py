# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=py-h-krotka-z-lista-w-srodku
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
"""py-h-krotka-z-lista-w-srodku — Python: krotka jest niezmienna, a jednak się zmieniła (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="py-h-krotka-z-lista-w-srodku", domain="python",
             level=4, tags=["edge"],
             title="Python: krotka jest niezmienna, a jednak się zmieniła (H)",
             prompt=(
                 "`t = (1, [2, 3])` — krotka. Potem `t[1].append(4)` przechodzi bez błędu i "
                 "`t` wygląda teraz na `(1, [2, 3, 4])`. Student twierdzi, że „krotki są "
                 "niezmienne, więc to niemożliwe”. Co dokładnie jest niezmienne i jakie to ma "
                 "konsekwencje dla kluczy słownika?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["referencj", "wskaźnik", "wskaznik", "odniesien"],
                 ["elementów", "elementu", "składow", "sklad"],
                 ["lista w środku", "lista w srodku", "lista jest mutowaln", "obiekt mutowaln",
                  "wewnętrzn"],
                 ["unhashable", "niehashowaln", "nie jest hashowaln", "nienashowaln"],
                 ["hash", "hasz", "klucz", "kluczem"],
             ]),
             solution=(
                 "Niezmienność krotki dotyczy ZBIORU REFERENCJI, a nie obiektów, na które te "
                 "referencje wskazują. Krotka obiecuje, że nie zmieni się lista jej ELEMENTÓW — "
                 "nie da się podmienić `t[1]` na inny obiekt ani skrócić krotki. Ale `t[1]` to "
                 "referencja do LISTY, a lista jest mutowalna, więc `append` zmienia obiekt, nie "
                 "krotkę: adresy elementów i ich liczba zostają te same. Stąd „niezmienna, a "
                 "się zmieniła” — zmieniło się TO, NA CO wskazuje. Konsekwencja dla słowników "
                 "jest poważna: klucz musi być HASHOWALNY, a hash liczy się z wartości "
                 "elementów; krotka zawierająca LISTĘ jest NIEHASHOWALNA (`unhashable type: "
                 "'list'`), więc nie może być KLUCZEM. Krotka złożona z samych niemutowalnych "
                 "elementów jest bezpiecznym KLUCZEM, bo jej hash się nie zmieni. Gdyby jednak "
                 "w środku znalazł się mutowalny obiekt z własnym `__hash__` (np. klasa, która "
                 "go definiuje), a potem zmieniłaby się jego wartość, hash krotki przestałby "
                 "odpowiadać wcześniej zapisanemu — i obiekt „zniknąłby” ze słownika. Wniosek: "
                 "niezmienność jest płytka; do kluczy bierz tylko struktury niemutowalne do "
                 "sameGO DNA."
             ),
             expect="""Niezmienny jest zestaw referencji, nie obiekty w środku; krotka z listą jest niehashowalna, więc nie może być kluczem.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: elementów, elementu, składow, sklad, lista w środku, lista w srodku, lista jest mutowaln, obiekt mutowaln, wewnętrzn.""")
]


def fill() -> None:
    register(_T)
