"""linux-v-systemd-zaleznosci — Linux: zależności i restart usługi systemd

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="linux-v-systemd-zaleznosci", domain="linux", difficulty=4,
             title="Linux: zależności i restart usługi systemd",
             prompt=(
                 "Usługa wstaje przed bazą danych i kończy się błędem. Opisz, jak wymusić poprawną "
                 "kolejność startu i co zrobić, gdy baza padnie już po starcie."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["after", "before"],
                 ["requires", "wants", "binds to"],
                 ["nie gwarantuje", "kolejność", "kolejność startu"],
                 ["restart", "on-failure", "restartsec"],
                 ["ready", "gotowości", "nasłuchuje", "port"],
                 ["execstartpre", "wait", "healthcheck", "sprawdz"],
             ]),
             solution=(
                 "Kolejność startu ustalają `After=` / `Before=`, ale to tylko porządek, a nie "
                 "warunek gotowości — `After=` NIE GWARANTUJE, że usługa obok już przyjmuje "
                 "połączenia. Do twardej zależności służą `Requires=` albo `Wants=` (słabsze) i "
                 "`BindsTo=`. Gdy baza padnie po starcie, ratunkiem jest sekcja `Restart=on-failure` "
                 "z `RestartSec=` i ponawianie. Najpewniejsze rozwiązanie: własny `ExecStartPre` "
                 "czekający na gotowość (nasłuchujący PORT albo healthcheck) i typ jednostki "
                 "odzwierciedlający gotowość."
             ),
             expect="After=/Requires= to nie gotowość; Restart=on-failure + czekanie na port.")
]


def fill() -> None:
    register(_T)
