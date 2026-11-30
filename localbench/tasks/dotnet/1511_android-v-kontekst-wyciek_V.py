# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=android-v-kontekst-wyciek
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
"""android-v-kontekst-wyciek — Android: kontekst aktywności trzymany w obiekcie (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='android-v-kontekst-wyciek', domain='android',
             level=5,
             tags=['statyczna'],
             title='Android: kontekst aktywności trzymany w obiekcie (V)',
             prompt='Aplikacja z czasem zużywa coraz więcej pamięci, a po obrocie ekranu rośnie liczba aktywności w pamięci. Co jest przyczyną i jak to poprawić?',
             max_tokens=950,
             evaluator=must_have([
                 ['kontekst aktywności', 'kontekstu aktywności', 'kontekstu ekranu'],
                 ['wyciek pamięci', 'wyciek pamieci'],
                 ['applicationcontext', 'kontekstu aplikacji'],
                 ['singleton', 'statyczny', 'dłużej niż aktywność', 'dluzej niz aktywnosc'],
             ]),
             solution='Obiekt żyjący dłużej niż AKTYWNOŚĆ (singleton, obiekt STATYCZNY, wątek w tle) trzyma jej KONTEKST, więc aktywność nie może zostać zwolniona — to WYCIEK pamięci. Po każdym obrocie ekranu powstaje nowa aktywność, a stara zostaje w pamięci, stąd rosnąca liczba. Poprawka: w miejscach długotrwałych używać kontekstu APLIKACJI (ApplicationContext), a nie aktywności; nie przechowywać widoków ani kontekstu aktywności w polach statycznych; zwalniać rejestracje i wywołania zwrotne w odpowiednim momencie CYKLU życia. Diagnostyka: narzędzie do podglądu pamięci i śledzenie wycieków pokaże, kto trzyma referencję. Zasada: obiekt dłuższy niż ekran nie może znać kontekstu ekranu.',
             expect="""Obiekt żyjący dłużej niż AKTYWNOŚĆ (singleton, obiekt STATYCZNY, wątek w tle) trzyma jej KONTEKST, więc aktywność nie może zostać zwolniona — to WYCIEK pamięci.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kontekst aktywności, kontekstu aktywności, kontekstu ekranu, applicationcontext, kontekstu aplikacji.""")
]


def fill() -> None:
    register(_T)
