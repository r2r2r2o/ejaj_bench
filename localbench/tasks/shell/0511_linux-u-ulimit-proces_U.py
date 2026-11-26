"""linux-u-ulimit-proces — Linux: limit deskryptorów a działający proces

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="linux-u-ulimit-proces", domain="linux", difficulty=5,
             title="Linux: limit deskryptorów a działający proces",
             prompt=(
                 "Serwer odrzuca nowe połączenia, gdy liczba otwartych plików przekroczy tysiąc. "
                 "Podniesienie limitu w konfiguracji nie pomogło. Wyjaśnij dlaczego i co zrobić."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["ulimit", "rlimit", "limit"],
                 ["proces", "uruchomion", "restart", "nowy"],
                 ["soft", "hard", "miękk", "tward"],
                 ["limits.conf", "systemd", "limitnofile", "limits.d"],
                 ["dziedzicz", "przejmuje", "od rodzica", "przy starcie"],
                 ["getrlimit", "proc/", "sprawdz", "weryfikacj"],
             ]),
             solution=(
                 "Limit `ULIMIT` jest przypisany do PROCESU w chwili jego startu i DZIEDZICZONY po "
                 "rodzicu — zmiana pliku konfiguracyjnego nie działa wstecz. Trzeba ZRESTARTOWAĆ "
                 "proces (albo całą usługę), żeby nowy limit został PRZYJĘTY. Drugi warunek: "
                 "wartość musi mieścić się w twardym limicie (`HARD`), bo miękkiego nie podniesiesz "
                 "ponad twardy bez uprawnień. Miejsce ustawienia zależy od drogi startu: "
                 "`/etc/security/limits.conf` i `limits.d` działają dla logowania PAM, a usługa "
                 "systemd potrzebuje `LimitNOFILE=` w jednostce. Weryfikacja: odczytać bieżącą "
                 "wartość z `proc` albo przez `getrlimit`, nie z pliku."
             ),
             expect="Limit dziedziczony przy starcie — trzeba restartu; LimitNOFILE dla systemd.")
]


def fill() -> None:
    register(_T)
