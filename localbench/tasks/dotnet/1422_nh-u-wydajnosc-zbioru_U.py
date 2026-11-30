# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nh-u-wydajnosc-zbioru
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
"""nh-u-wydajnosc-zbioru — NHibernate: raport ładuje pół bazy, żeby policzyć sumę

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-u-wydajnosc-zbioru", domain="nhibernate", level=6,
             tags=["statyczna"],
             title="NHibernate: raport ładuje pół bazy, żeby policzyć sumę",
             prompt=(
                 "Raport pobiera ogromną liczbę encji do pamięci i liczy sumy w kodzie. Opisz, "
                 "jak przenieść pracę do bazy i jakie ograniczenia tej warstwy trzeba przy tym "
                 "uwzględnić."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["projekcj", "dto", "tylko potrzebn", "tylko potrzebne", "kolumn", "wybrane pola", "bez encji"],
                 ["agregacj", "sum", "grupowan", "group", "liczy baza", "w bazie"],
                 ["stronic", "stronicowan", "porcj", "tylko tyle", "limit", "offset", "parti"],
                 ["identyfikator", "klucz", "tylko id", "dwa kroki", "dwóch kroków", "dwuch krokow"],
                 ["bufor", "flush", "pamięc", "pamiec", "kontekst", "czyść", "czysc", "odczyt tylko"],
             ]),
             solution=(
                 "Podstawa: PROJEKCJA na to, co potrzebne (DTO), zamiast ładowania całych encji "
                 "— encja to cały wiersz plus śledzenie stanu. Dalej: przenieść do bazy to, co "
                 "baza robi lepiej — AGREGACJĘ i GRUPOWANIE, a nie sumowanie w kodzie; "
                 "STRONICOWANIE dużych wyników i przetwarzanie PARTIAMI; ograniczać liczbę "
                 "encji w kontekście (czyścić/czytać tylko do odczytu), bo śledzenie kosztuje "
                 "PAMIĘĆ. Ograniczenia tej warstwy: zapytania o agregaty muszą być zgodne z "
                 "dialektem dostawcy; łączenie kolekcji przy stronicowaniu daje błędne liczby "
                 "wierszy (trzeba dwóch kroków: najpierw IDENTYFIKATORY strony, potem dane); "
                 "nie każdą logikę da się wyrazić w zapytaniu. Zasada: im mniej encji w pamięci, "
                 "tym szybciej i stabilniej — a mierzyć trzeba planem zapytania i czasem, nie "
                 "wrażeniem."
             ),
             expect="""Projekcja DTO i agregacja w bazie, stronicowanie partiami, mniej encji w kontekście; dwa kroki przy łączeniu kolekcji.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: bufor, flush, pamięc, pamiec, kontekst, czyść, czysc, odczyt tylko.""")
]


def fill() -> None:
    register(_T)
