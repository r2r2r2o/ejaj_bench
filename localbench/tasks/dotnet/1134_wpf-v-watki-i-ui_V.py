# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wpf-v-watki-i-ui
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
"""wpf-v-watki-i-ui — WPF: aplikacja zawiesza się przy dłuższej operacji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wpf-v-watki-i-ui", domain="wpf", level=5,
             tags=["statyczna"],
             title="WPF: aplikacja zawiesza się przy dłuższej operacji",
             prompt=(
                 "Po kliknięciu przycisku okno przestaje reagować, a o postępie prac nic nie "
                 "wiadomo aż do końca. Opisz, jak zorganizować taką operację i jak bezpiecznie "
                 "odświeżać to, co widać na ekranie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["wątk", "watek", "tło", "tle", "asynchroniczn", "await", "zadani", "zadan"],
                 ["interfejs", "ui", "główn", "glown", "dispatcher", "kontekst"],
                 ["aktualizacj", "powiadomien", "marshall", "przenie"],
                 ["anulowan", "postęp", "postep", "blokad", "wyjątk", "wyjatek"],
             ]),
             solution=(
                 "Długa praca na WĄTKU INTERFEJSU blokuje pętlę komunikatów, dlatego okno nie "
                 "odpowiada. Trzeba przenieść OPERACJĘ do WĄTKU TŁA (zadanie ASYNCHRONICZNE albo "
                 "osobny wątek) i AWAIT zamiast czekać synchronicznie. Aktualizacja widoku musi "
                 "wrócić na WĄTEK INTERFEJSU (DISPATCHER/kontekst synchronizacji) — inaczej dostaje "
                 "się wyjątek albo ciche błędy; bezpiecznie jest zgłaszać POWIADOMIENIA o zmianie "
                 "po przejściu na właściwy wątek. Do tego: POSTĘP raportowany przyrostowo, "
                 "możliwość ANULOWANIA, obsługa WYJĄTKÓW z wątku tła (inaczej giną) i blokada "
                 "ponownego uruchomienia w trakcie pracy. Wniosek: interfejs ma być wolny, a "
                 "wątek tła nie może dotykać widoku bezpośrednio."
             ),
             expect="Praca w wątku tła z await, aktualizacje przez Dispatcher, postęp i anulowanie, obsługa wyjątków.")
]


def fill() -> None:
    register(_T)
