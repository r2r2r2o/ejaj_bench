# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gcp-u-multi-tenant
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
"""gcp-u-multi-tenant — GCP: wielu klientów w jednej infrastrukturze

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-u-multi-tenant", domain="gcp", level=6,
             tags=["statyczna"],
             title="GCP: wielu klientów w jednej infrastrukturze",
             prompt=(
                 "Ten sam produkt ma być wydany wielu klientom w jednej infrastrukturze. "
                 "Opisz model izolacji i wskaż, gdzie izolacja pozornie istnieje, a w praktyce "
                 "przecieka."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["izolacj", "rozdziel", "separacj", "tenant", "dzierżawc", "dzierzawc"],
                 ["projekt", "konto", "organizacj", "granic", "hierarchi"],
                 ["tożsamośc", "tozsamosc", "rol", "uprawnie", "least privilege", "najmniejsz"],
                 ["dane", "wspóln", "wspoln", "baza", "schemat", "wiersz", "filtr", "sąsiedztwo", "sasiedztwo"],
                 ["kwot", "limit", "hałaś", "halas", "noisy neighbour", "sąsiad", "zasob"],
             ]),
             solution=(
                 "Izolacja ma trzy warstwy i każdą trzeba rozstrzygnąć osobno. (1) GRANICA "
                 "ZASOBÓW: najbezpieczniej PROJEKT (albo konto) na klienta — daje twardą "
                 "granicę uprawnień, KWOT i rozliczeń; wspólny projekt jest tańszy, ale granicę "
                 "trzeba wtedy odtworzyć miękko. (2) TOŻSAMOŚĆ: role nadawane na poziomie "
                 "klienta, NIGDY wspólna rola na całość, bo jedna pomyłka w WIĄZANIU otwiera "
                 "wszystkich. (3) DANE: współdzielona BAZA wymaga FILTRA wierszy w każdym "
                 "zapytaniu — jedno zapomniane zapytanie i klient widzi SĄSIADA; dlatego "
                 "izolację danych egzekwuje się warstwą (widoki, polityki wierszy) albo "
                 "rozdziela się SCHEMATY/instancje. Pozorna izolacja: wspólne KWOTY i wspólna "
                 "pamięć podręczna — jeden klient hałasujący (noisy neighbour) dławi pozostałych, "
                 "a wpisy w cache bez klucza klienta mieszają odpowiedzi. Dlatego limit na "
                 "klienta i klucz dzierżawcy w każdym kluczu cache to część architektury, nie "
                 "optymalizacja."
             ),
             expect="""Projekt na klienta, role per klient, filtr wierszy lub osobny schemat, limity i klucz najemcy w cache.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: izolacj, rozdziel, separacj, tenant, dzierżawc, dzierzawc.""")
]


def fill() -> None:
    register(_T)
