# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tool-u-obrazy-architektura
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
"""tool-u-obrazy-architektura — Narzędzia: obraz działa lokalnie, a nie na serwerze

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="tool-u-obrazy-architektura", domain="narzedzia", level=6,
             title="Narzędzia: obraz działa lokalnie, a nie na serwerze",
             prompt=(
                 "Ten sam obraz uruchomiony na laptopie działa, a na maszynie produkcyjnej kończy "
                 "się natychmiastowym błędem. Opisz prawdopodobne przyczyny i plan weryfikacji."
             ),
             max_tokens=1300,
             evaluator=must_have([
                 ["architektur", "platform", "x86", "arm"],
                 ["tag", "latest", "niedeterministycz", "inny obraz"],
                 ["zależn", "bibliotek", "natywn", "glibc"],
                 ["użytkownik", "root", "uid", "uprawnieni"],
                 ["konfiguracj", "sekret", "zmienna", "wolumen"],
                 ["log", "dziennik", "zdarzeni", "inspekcj"],
             ]),
             solution=(
                 "Trzy klasy przyczyn. Pierwsza: ARCHITEKTURA — obraz zbudowany pod jedną platformę "
                 "nie uruchomi się pod inną, a objawem bywa natychmiastowy błąd formatu. Druga: "
                 "NIEDETERMINISTYCZNY tag (np. `latest`) sprawia, że na serwerze leży zupełnie inny "
                 "obraz niż lokalnie, więc różnią się wersje BIBLIOTEK i zależności NATYWNYCH. "
                 "Trzecia: środowisko uruchomienia — inny UŻYTKOWNIK i UID, brakujące UPRAWNIENIA do "
                 "wolumenów, inna KONFIGURACJA i brakujące sekrety lub zmienne. Plan: porównać "
                 "identyfikator obrazu po obu stronach, sprawdzić architekturę i LOGI startu — "
                 "natychmiastowy błąd zwykle pada jeszcze przed aplikacją."
             ),
             expect="""Architektura, tag niedeterministyczny, użytkownik/konfiguracja; porównać ID.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zależn, bibliotek, natywn, glibc, log, dziennik, zdarzeni, inspekcj.""")
]


def fill() -> None:
    register(_T)
