"""webforms-h-sesja-a-sklep — WebForms: koszyk w pamięci serwera ginie po restarcie

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-h-sesja-a-sklep", domain="webforms", difficulty=3,
             tags=["edge", "statyczna"],
             title="WebForms: koszyk w pamięci serwera ginie po restarcie",
             prompt=(
                 "Sklep trzyma zawartość koszyka po stronie aplikacji; po ponownym uruchomieniu "
                 "witryny klienci tracą zawartość, a przy kilku maszynach koszyk bywa niespójny. "
                 "Wyjaśnij przyczyny i wskaż lepsze miejsce przechowywania."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["sesj", "stan", "pamięc", "pamiec", "proces"],
                 ["restart", "recykl", "przeładowan", "przeladowan", "utrat", "ginie", "znika"],
                 ["serwer", "maszyn", "węzł", "wezl", "wiele", "rozproszon", "rozproszon"],
                 ["trwa", "baz", "magazyn", "cookie", "identyfikator", "zapisan"],
             ]),
             solution=(
                 "Dwie przyczyny: (1) stan SESJI trzymany w PAMIĘCI PROCESU znika przy RESTARCIE/"
                 "RECYKLINGU aplikacji, bo był tylko w pamięci; (2) przy WIELU SERWERACH każdy ma "
                 "własną pamięć, więc żądanie trafiające na inną MASZYNĘ/WĘZEŁ widzi pustą sesję, "
                 "chyba że jest przyklejanie sesji (kruche i nierówne). Lepsze miejsce: TRWAŁY "
                 "MAGAZYN — BAZA albo rozproszona pamięć podręczna jako wspólne źródło, z kluczem "
                 "będącym IDENTYFIKATOREM sesji/koszyka z COOKIE. Wtedy restart nie gubi danych, a "
                 "każdy serwer czyta to samo. Dodatkowo: koszyk warto wiązać z kontem, a nie tylko "
                 "z sesją, i mieć politykę wygasania nieużywanych. Uwaga na dane wrażliwe: nie "
                 "trzymać ich w COOKIE jawnie; cookie ma tylko identyfikator."
             ),
             expect="Sesja w pamięci procesu ginie przy restarcie i nie jest wspólna dla serwerów; trwały magazyn z identyfikatorem w cookie.")
]


def fill() -> None:
    register(_T)
