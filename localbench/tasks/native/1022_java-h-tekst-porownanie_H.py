# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=java-h-tekst-porownanie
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
"""java-h-tekst-porownanie — Java: porównanie tekstów działa na testach, a pada w produkcji

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="java-h-tekst-porownanie", domain="java", level=4,
             tags=["edge"],
             title="Java: porównanie tekstów działa na testach, a pada w produkcji",
             prompt=(
                 "Fragment, który porównuje napisy operatorem dwuznakowym, przechodzi wszystkie "
                 "testy, a po wdrożeniu przestaje działać. Wyjaśnij, czym różnią się dwa rodzaje "
                 "napisu w tym języku i jak porównywać je poprawnie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["pula", "puli", "pool", "stałych", "stalych", "internowan", "jedna instancja"],
                 ["referencj", "adres", "tożsamośc", "tozsamosc", "ten sam obiekt", "wskaźnik"],
                 ["nowy obiekt", "nowa instancja", "new string", "runtime", "dynamiczn", "zbudowan"],
                 ["equals", "równoś", "rownos", "wartośc", "wartosc", "znak"],
             ]),
             solution=(
                 "Napisy z literału trafiają do PULI STAŁYCH, więc dwa identyczne literały to "
                 "JEDNA INSTANCJA i operator porównujący REFERENCJE przypadkiem zwraca prawdę. "
                 "Napis ZBUDOWANY w czasie działania (konkatenacja ze zmienną, odczyt z pliku) "
                 "jest NOWYM OBIEKTEM, więc ten sam operator porównuje TOŻSAMOŚĆ, nie WARTOŚĆ — "
                 "i zwraca fałsz. Poprawnie: zawsze EQUALS, a przy porównaniu z literałem "
                 "odwrotna kolejność (literał.equals(zmienna)) chroni przed brakiem wartości. "
                 "Testy przechodzą, bo w testach dane są literałami z tej samej puli."
             ),
             expect="Literał z puli stałych vs nowy obiekt; operator porównuje referencję, trzeba equals.")
]


def fill() -> None:
    register(_T)
