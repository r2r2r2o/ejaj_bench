# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gcp-h-zapytanie-drogi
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""gcp-h-zapytanie-drogi — GCP: zapytanie o jeden rekord kosztuje jak skan całości

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-h-zapytanie-drogi", domain="gcp", level=3,
             tags=["statyczna"],
             title="GCP: zapytanie o jeden rekord kosztuje jak skan całości",
             prompt=("Firestore Standard w GCP zawiera miliardy dokumentów. Zapytanie zwraca "
                     "jeden dokument, lecz rozlicza dużo odczytów wpisów indeksu. Od czego "
                     "zależy koszt i jak zbadać oraz ograniczyć liczbę odczytów?"),
             max_tokens=600,
             evaluator=must_have([
                 ["partii odczytanych wpis", "partie wpis", "index entries"],
                 ["plan", "query explain"],
                 ["indeks złożon", "indeks zlozon", "composite index"],
                 ["selektywn", "kolejność filtr", "kolejnosc filt", "zakres", "range"],
             ]),
             solution=("W Firestore Standard rozliczenie zależy od odczytów dokumentów i, "
                       "dla podlegających opłacie zapytań, partii odczytanych wpisów indeksu; "
                       "obowiązują wyjątki zależne od rodzaju i liczby pól zakresowych. Jeden "
                       "wynik nie gwarantuje małej liczby skanowanych wpisów. Sprawdź Query Explain "
                       "i metryki dokumentów oraz wpisów indeksu, a potem zmniejsz zakres skanu: "
                       "dobierz indeks złożony i kolejność pól zakresowych, zaczynając od bardziej "
                       "selektywnego, oraz sprawdź efekt i bieżący cennik. Brak wymaganego indeksu "
                       "w Standard zwykle skutkuje błędem, nie automatycznym skanem kolekcji. "
                       "Projekcja pól nie oznacza automatycznie mniejszej liczby rozliczanych odczytów."),
             expect="""Firestore Standard: koszty dokumentów i kwalifikujących się wpisów indeksu, Query Explain, selektywność i odpowiedni indeks; istnieją wyjątki cennika.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: partii odczytanych wpis, partie wpis, index entries, indeks złożon, indeks zlozon, composite index.""")
]


def fill() -> None:
    register(_T)
