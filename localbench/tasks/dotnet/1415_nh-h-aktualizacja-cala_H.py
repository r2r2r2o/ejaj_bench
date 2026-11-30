# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nh-h-aktualizacja-cala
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
"""nh-h-aktualizacja-cala — NHibernate: zapis nadpisuje cudze zmiany bez ostrzeżenia

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-h-aktualizacja-cala", domain="nhibernate", level=4,
             tags=["edge", "statyczna"],
             title="NHibernate: zapis nadpisuje cudze zmiany bez ostrzeżenia",
             prompt=(
                 "Dwie osoby edytują ten sam rekord; zapis drugiej po cichu niszczy zmiany "
                 "pierwszej. Wyjaśnij, czego brakuje, i jak wykryć taką kolizję."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wersj", "wersjonowan", "licznik", "znacznik", "timestamp", "stempel"],
                 ["konflikt", "kolizj", "równoczesn", "rownoczesn", "sprawdź", "sprawdz"],
                 ["wyjątek", "wyjatek", "błąd", "blad", "zgłoś", "zglos", "poinformuj", "odrzuć", "odrzuc"],
                 ["ostateczn", "ostatni", "nadpis", "wygra", "zgub", "utrac"],
             ]),
             solution=(
                 "Brakuje KONTROLI WERSJI wiersza: każda encja powinna mieć LICZNIK WERSJI (albo "
                 "ZNACZNIK czasu), który rośnie przy każdym zapisie. Warstwa dołącza go do "
                 "warunku aktualizacji, więc jeśli wiersz zmienił się od czasu odczytu, zapis "
                 "dotknie zera rekordów i zostanie zgłoszony KONFLIKT (WYJĄTEK). Bez tego "
                 "obowiązuje zasada „ostatni NADPISUJE” i zmiany pierwszej osoby po cichu "
                 "GINĄ. W aplikacji trzeba to obsłużyć świadomie: pokazać KOMUNIKAT o konflikcie, "
                 "odświeżyć dane i pozwolić użytkownikowi scalić — albo zdecydować, że ostatni "
                 "wygrywa (świadomie, nie przypadkiem). Dla operacji bezstanowych zamiast "
                 "wersji wystarczy warunek na oczekiwaną wartość pola."
             ),
             expect="""Brak licznika wersji; konflikt wykrywa się porównaniem wersji i zgłasza zamiast nadpisywać.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wyjątek, wyjatek, błąd, blad, zgłoś, zglos, poinformuj, odrzuć, odrzuc.""")
]


def fill() -> None:
    register(_T)
