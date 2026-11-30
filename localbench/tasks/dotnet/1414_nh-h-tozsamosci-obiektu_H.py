# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nh-h-tozsamosci-obiektu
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
"""nh-h-tozsamosci-obiektu — NHibernate: dwie zmienne wskazują ten sam wiersz, a obiekty są różne

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-h-tozsamosci-obiektu", domain="nhibernate", level=4,
             tags=["edge", "statyczna"],
             title="NHibernate: dwie zmienne wskazują ten sam wiersz, a obiekty są różne",
             prompt=(
                 "Dwa konteksty pobierają ten sam wiersz i zwracają różne instancje; porównanie "
                 "ich daje fałsz. Wyjaśnij, czym jest tożsamość encji w tej warstwie i jak je "
                 "porównywać."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["sesj", "session", "zakres", "scope", "jednostka pracy", "unit of work"],
                 ["jeden obiekt", "ta sama instancja", "mapa tożsamośc", "mapa tozsamosci", "keš", "kesz", "cache"],
                 ["identyfikator", "klucz główn", "klucz glown", "id", "równośc", "rownosc"],
                 ["równośc", "rownosc", "equals", "hashcode", "wartościow", "wartosciow"],
             ]),
             solution=(
                 "Tożsamość obiektu gwarantuje KONTEKST (SESJA): w obrębie jednej sesji ten sam "
                 "wiersz jest TĄ SAMĄ INSTANCJĄ, bo warstwa trzyma MAPĘ TOŻSAMOŚCI. Dwie różne "
                 "sesje to dwa niezależne konteksty, więc powstaną DWA OBIEKTY reprezentujące "
                 "jeden wiersz — i domyślne porównanie referencji zwróci fałsz. Zasady: encje "
                 "porównywać po KLUCZU GŁÓWNYM, definiując RÓWNOŚĆ i SKRÓT na podstawie "
                 "identyfikatora (z ostrożnością dla obiektów jeszcze niezapisanych), a nie po "
                 "referencji ani po wszystkich polach. Kolejna konsekwencja: zakres sesji "
                 "wyznacza granice spójności — poza nim dane mogą się różnić."
             ),
             expect="""Tożsamość ważna w obrębie sesji; dwie sesje dają dwa obiekty. Porównywać po kluczu głównym.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: jeden obiekt, ta sama instancja, mapa tożsamośc, mapa tozsamosci, keš, kesz, cache, identyfikator, klucz główn, klucz glown, id, równośc, rownosc, równośc, rownosc, equals, hashcode, wartościow, wartosciow.""")
]


def fill() -> None:
    register(_T)
