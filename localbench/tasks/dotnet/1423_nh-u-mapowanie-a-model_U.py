# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nh-u-mapowanie-a-model
# verifier_kind=rubric_judge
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""nh-u-mapowanie-a-model — NHibernate: model obiektowy i schemat bazy ciągną w różne strony

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-u-mapowanie-a-model", domain="nhibernate", level=6,
             tags=["statyczna"],
             title="NHibernate: model obiektowy i schemat bazy ciągną w różne strony",
             prompt=(
                 "Model dziedziny jest czysty, a schemat bazy ma tabele dopasowane do raportów. "
                 "Opisz, jak pogodzić oba światy i jakie kompromisy trzeba wybrać."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["mapowan", "konfiguracj", "map", "odwzorowan", "tabela", "kolumn"],
                 ["widok", "zapytan", "raport", "projekcj", "dto", "warstwa odczytu", "osobny model"],
                 ["normalizacj", "denormalizacj", "duplikacj", "zdenormaliz", "wydajnośc", "wydajnosc"],
                 ["kompromis", "wybór", "wybor", "decyzja", "świadom", "swiadom", "koszt"],
                 ["migracj", "wersjonowan", "zmian", "rozwoju", "utrzyman", "ewolucj"],
             ]),
             solution=(
                 "Dwa światy mają różne cele: model dziedziny dba o reguły i nazwy, schemat bazy "
                 "o wydajność zapytań i RAPORTY. Pogodzenie: (1) MAPOWANIE między nimi, w tym "
                 "obiekty wartości i tabele pomocnicze, z jawną KONFIGURACJĄ zamiast domysłów; "
                 "(2) osobna WARSTWA ODCZYTU — WIDOKI albo PROJEKCJE/ DTO pod RAPORTY, żeby nie "
                 "zginać modelu pod zapytania; (3) świadoma NORMALIZACJA albo "
                 "DENORMALIZACJA z komentarzem, co jest CELOWE; (4) MIGRACJE i WERSJONOWANIE "
                 "schematu, bo oba światy będą się zmieniać. Kompromisy: pełna normalizacja "
                 "upraszcza model, ale mnoży złączenia i spowalnia raporty; denormalizacja "
                 "przyspiesza odczyt, ale przenosi koszt na zapis i spójność; mapowanie złożone "
                 "(dziedziczenie, kolekcje z wartościami) daje czysty model, ale trudniejsze "
                 "zapytania. Wybór jest DECYZJĄ, nie domyślną konfiguracją — i trzeba ją "
                 "zapisać, bo wraca przy każdej zmianie."
             ),
             expect="Mapowanie i osobna warstwa odczytu dla raportów; świadoma normalizacja, kompromis zapis vs odczyt, migracje.")
]


def fill() -> None:
    register(_T)
