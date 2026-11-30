# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=webforms-v-postback-a-logika
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""webforms-v-postback-a-logika — WebForms: dane pobrane dwa razy albo wcale

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-v-postback-a-logika", domain="webforms", level=5,
             tags=["statyczna"],
             title="WebForms: dane pobrane dwa razy albo wcale",
             prompt=(
                 "Strona raz wykonuje zapytanie do bazy dwa razy, a raz w ogóle go nie wykonuje — "
                 "zależnie od tego, czy przyszło kliknięcie. Wyjaśnij, jak rozróżnić sytuacje i "
                 "gdzie umieścić logikę."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pierwsz", "pierwsze wejści", "pierwsze wejscie", "odpowiedź zwrotn", "odpowiedz zwrotn", "postback"],
                 ["warunk", "rozróżni", "rozrozni", "sprawdzen", "flaga", "ispostback"],
                 ["zdarzen", "obsług", "obslug", "etap", "kolejnośc", "kolejnosc"],
                 ["ładuj", "laduj", "wypełniaj", "wypelniaj", "dane", "bindowan"],
             ]),
             solution=(
                 "Trzeba rozróżnić PIERWSZE WEJŚCIE od ODPOWIEDZI ZWROTNEJ (POSTBACK) i nie "
                 "mieszać faz: dane wypełnia się WARUNKOWO, tzn. pełne ŁADOWANIE danych tylko przy "
                 "pierwszym wejściu, a przy odpowiedzi zwrotnej po sprawdzeniu WARUNKU/flagi. "
                 "Drugi problem to KOLEJNOŚĆ: wypełnianie w fazie, która biegnie przed obsługą "
                 "ZDARZEŃ, nadpisuje wybór użytkownika; dlatego odczyt i bindowanie powinny być w "
                 "jawnym ETAPIE, świadomie wybranym. Praktyka: dane odtwarzać z widoku stanu albo "
                 "ładować ponownie tylko wtedy, gdy to konieczne; logikę biznesową umieszczać w "
                 "obsłudze zdarzeń, a nie w ogólnym przebiegu strony. Test: wejście bezpośrednie "
                 "i kliknięcie powinny dać tę samą zawartość, ale różną liczbę OPERACJI na bazie "
                 "— to widać w logach zapytań."
             ),
             expect="""Rozróżnić pierwsze wejście od postbacku, warunkowe ładowanie, logika w obsłudze zdarzeń i właściwy etap.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: ładuj, laduj, wypełniaj, wypelniaj, dane, bindowan.""")
]


def fill() -> None:
    register(_T)
