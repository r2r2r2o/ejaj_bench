# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cpp-v-const-i-wskaznik-do-elementu
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""cpp-v-const-i-wskaznik-do-elementu — C++: const obiecuje, a wektor się zmienia (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cpp-v-const-i-wskaznik-do-elementu", domain="cpp",
             level=5,
             title="C++: const obiecuje, a wektor się zmienia (V)",
             prompt=(
                 "Funkcja przyjmuje `const std::vector<int>& dane`, zapamiętuje `&dane[0]` i "
                 "przekazuje wskaźnik dalej. Wywołujący w międzyczasie dodaje element do "
                 "wektora, a zapisany wskaźnik zaczyna pokazywać śmieci. Kompilator nie zgłasza "
                 "błędu. Wyjaśnij, co gwarantuje `const`, a czego nie."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["nie gwarantuje", "nie zapewnia", "nie chroni", "nie znaczy", "nie oznacza"],
                 ["realokacj", "realokacj", "przydzieli now", "nowy bufor", "nowa pamięc",
                  "nowa pamiec", "przeniesie"],
                 ["nieważn", "niewazn", "unieważni", "uniewazni", "wisząc", "wiszacy"],
                 ["referencj", "wskaźnik", "wskaznik", "adres"],
                 ["rezerwuj", "reserve", "stabiln", "kontener inny", "indeks", "iterator"],
             ]),
             solution=(
                 "`const` na referencji mówi wyłącznie, że ta funkcja nie wywoła metod "
                 "modyfikujących PRZEZ TĘ referencję. NIE gwarantuje, że obiekt nie zmieni się "
                 "w inny sposób: wołający może go zmienić, bo ma do niego własny, "
                 "niestały dostęp. Dodanie elementu do wektora może wymusić REALOKACJĘ — "
                 "przydzielenie NOWEGO bufora i przeniesienie danych — a wtedy zapamiętany "
                 "wskaźnik do starego bufora staje się NIEWAŻNY (wiszący). Kompilator milczy, "
                 "bo typy się zgadzają; to błąd czasu wykonania, nie kompilacji. Poprawki: "
                 "jeśli potrzebna jest stabilność adresów, wybrać kontener, który jej "
                 "gwarantuje — `std::deque` (adresy elementów przeżywają wstawianie na końcu i "
                 "początku) albo `std::list`/`std::map` (elementy nie są przenoszone); ewentualnie "
                 "zarezerwować pojemność `reserve()` PRZED pobraniem adresu, choć to wymaga "
                 "założenia o przyszłości. Praktyczna zasada: nie przechowuj wskaźników ani "
                 "iteratorów do elementów kontenera dłużej niż do najbliższej operacji "
                 "modyfikującej; jeżeli to konieczne, przechowuj INDEKS, a nie adres. `const` "
                 "to kontrola interfejsu, nie zamrożenie pamięci."
             ),
             expect="""const chroni tylko przed modyfikacją przez tę referencję; realokacja wektora unieważnia wskaźnik — indeks, reserve lub deque.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie gwarantuje, nie zapewnia, nie chroni, nie znaczy, nie oznacza.""")
]


def fill() -> None:
    register(_T)
