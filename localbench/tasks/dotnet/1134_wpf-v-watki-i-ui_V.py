"""wpf-v-watki-i-ui — WPF: aplikacja zawiesza się przy dłuższej operacji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wpf-v-watki-i-ui", domain="wpf", difficulty=4,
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
