# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=soap-u-korelacja-i-diagnostyka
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
"""soap-u-korelacja-i-diagnostyka — SOAP: zgłoszenie klienta ginie między usługami

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="soap-u-korelacja-i-diagnostyka", domain="soap", level=6,
             tags=["statyczna"],
             title="SOAP: zgłoszenie klienta ginie między usługami",
             prompt=(
                 "Zgłoszenie dotyczy jednego wywołania, ale po drodze bierze udział kilka usług i "
                 "nikt nie potrafi powiedzieć, w której z nich coś poszło nie tak. Opisz, co "
                 "trzeba wprowadzić, żeby odpowiedź była możliwa."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["korelacj", "identyfikator", "znacznik", "numer żądania", "trace"],
                 ["log", "dziennik", "ślad", "slad", "zapis", "monitor"],
                 ["rozproszon", "wielu usług", "wielu uslug", "kilku system", "przepływ", "przeplyw", "łańcuch", "lancuch"],
                 ["przekaz", "propagacj", "dołącz", "dolacz", "nagłów", "naglow", "każdym wywołani", "kazdym wywolani"],
                 ["czas", "kolejnośc", "kolejnosc", "opóźnien", "opoznien", "porównan", "porownan"],
             ]),
             solution=(
                 "Wprowadzić IDENTYFIKATOR KORELACJI: przy pierwszym żądaniu nadawany jest "
                 "ZNACZNIK, który jest PRZEKAZYWANY (PROPAGACJA w NAGŁÓWKU) w KAŻDYM WYWOŁANIU do "
                 "kolejnych usług. Każda usługa pisze DZIENNIK/ŚLAD zawierający ten "
                 "IDENTYFIKATOR, znacznik CZASU i wynik, więc po zgłoszeniu można odtworzyć cały "
                 "PRZEPŁYW/ŁAŃUCH w systemie ROZPROSZONYM i zobaczyć, gdzie nastąpiło "
                 "OPÓŹNIENIE lub błąd. Porównanie CZASÓW i KOLEJNOŚCI zdarzeń pokazuje, która "
                 "usługa zawiodła. Warunki powodzenia: identyfikator musi być obowiązkowy "
                 "(generowany, gdy brak), spójny format, wspólny MONITORING i jednakowy format "
                 "zapisu, a także świadome decyzje o próbkowaniu przy dużym ruchu. Uwaga: bez "
                 "propagacji przez wszystkie warstwy (włącznie z asynchronicznymi) łańcuch się "
                 "rwie, a zegary maszyn trzeba synchronizować."
             ),
             expect="""Identyfikator korelacji propagowany w nagłówkach każdego wywołania, wspólny dziennik ze znacznikami czasu, porównanie śladów.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: rozproszon, wielu usług, wielu uslug, kilku system, przepływ, przeplyw, łańcuch, lancuch.""")
]


def fill() -> None:
    register(_T)
