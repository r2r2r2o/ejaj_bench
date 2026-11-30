# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mvvm-v-stan-ladowania
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""mvvm-v-stan-ladowania — MVVM: interfejs pozwala klikać w trakcie ładowania

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-v-stan-ladowania", domain="mvvm", level=5,
             tags=["statyczna"],
             title="MVVM: interfejs pozwala klikać w trakcie ładowania",
             prompt=(
                 "W trakcie pobierania danych użytkownik może uruchamiać akcje i wysyłać "
                 "operacje, co kończy się podwójnym zapisem. Wyjaśnij, jak opisać to w warstwie "
                 "prezentacji, żeby ekran sam się zabezpieczał."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["stan", "status", "tryb", "faza", "etap"],
                 ["zajęty", "zajety", "busy", "ładowani", "ladowani", "toczy", "w trakcie", "w toku"],
                 ["warunek", "dostępnośc", "dostepnosc", "canexecut", "zablokuj", "wyłącz", "wylacz"],
                 ["jeden", "spójn", "spojn", "z jednego miejsca", "wynika", "pochodn", "wyliczan", "wyliczan"],
             ]),
             solution=(
                 "Stan pracy trzeba wyeksponować jako część modelu widoku — nie wystarczy "
                 "lokalna zmienna w metodzie obsługi. Najprościej: właściwość „ZAJĘTY” (albo "
                 "FAZA), która jest prawdą w TRAKCIE operacji. Dostępność wszystkich akcji, "
                 "które nie mogą działać równolegle, musi WYNIKAĆ z tego samego WARUNKU — wtedy "
                 "interfejs sam wyłącza przyciski i nie trzeba pamiętać o każdym z osobna. "
                 "Uwaga na wznowienie: stan trzeba wyłączyć także przy BŁĘDZIE, nie tylko przy "
                 "sukcesie, inaczej interfejs zostaje zablokowany na zawsze — najczęstszy błąd "
                 "polega na ustawianiu stanu w ścieżce szczęśliwej. Jeżeli operacje mogą być "
                 "współbieżne, potrzebny LICZNIK aktywnych zadań, a nie jedna flaga logiczna."
             ),
             expect="""Właściwość zajętości jako źródło dostępności akcji; wyłączać także przy błędzie, licznik przy współbieżności.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: stan, status, tryb, faza, etap, zajęty, zajety, busy, ładowani, ladowani, toczy, w trakcie, w toku, jeden, spójn, spojn, z jednego miejsca, wynika, pochodn, wyliczan, wyliczan.""")
]


def fill() -> None:
    register(_T)
