# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nh-v-mapowanie-dziedziczenia
# verifier_kind=consistency
# execution_requirement=none
# capability_group=bazy_orm
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""nh-v-mapowanie-dziedziczenia — NHibernate: hierarchia klas w jednej tabeli robi się niespójna

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-v-mapowanie-dziedziczenia", domain="nhibernate", level=5,
             tags=["statyczna"],
             title="NHibernate: hierarchia klas w jednej tabeli robi się niespójna",
             prompt=(
                 "Hierarchia typów jest mapowana do jednej tabeli i pojawiają się problemy: "
                 "kolumny dopuszczają puste wartości, a część wierszy ma dane, których nie "
                 "powinna mieć. Wyjaśnij strategie mapowania dziedziczenia i ich konsekwencje."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["jedn tabel", "jedna tabela", "single table", "wspóln tabel", "wspolna tabela"],
                 ["osobn tabel", "osobna tabela", "table per", "tabela na klas", "tabela dla każdej"],
                 ["pust", "null", "dopuszczaln", "ograniczen", "integralnośc", "integralnos"],
                 ["zapytan", "złączen", "zlaczen", "join", "wydajnośc", "wydajnosc", "liczba tabel", "prost"],
             ]),
             solution=(
                 "Trzy strategie: (1) JEDNA TABELA na całą hierarchię — najprostsza i najszybsza "
                 "przy odczycie (brak ZŁĄCZEŃ), ale kolumny podtypów muszą być DOPUSZCZALNE, "
                 "więc baza nie wymusza INTEGRALNOŚCI, a wiersze mogą zawierać dane, których "
                 "dany podtyp nie powinien mieć; (2) OSOBNA TABELA dla części specyficznej "
                 "wspólna dla reszty — porządek kosztem ZŁĄCZEŃ; (3) TABELA NA "
                 "KAŻDĄ KLASĘ — najbardziej normalna, najwięcej połączeń. Wybór zależy od "
                 "proporcji zapytań: przy odczycie całej hierarchii jedna tabela wygrywa, przy "
                 "dużej liczbie kolumn specyficznych dla podtypów wygrywa podział. Problem z "
                 "pustymi wartościami nie jest błędem konfiguracji — jest ceną strategii i "
                 "trzeba ją przyjąć świadomie, ewentualnie przenosząc wymuszanie reguł do "
                 "warstwy aplikacji."
             ),
             expect="Jedna tabela dopuszcza puste kolumny podtypów; tabela na podtyp lub klasę daje integralność kosztem złączeń.")
]


def fill() -> None:
    register(_T)
