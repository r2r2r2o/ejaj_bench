"""postgres-v-read-committed-i-niepowtarzalny-odczyt — PostgreSQL: ten sam SELECT dwa razy daje różne sumy (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="postgres-v-read-committed-i-niepowtarzalny-odczyt", domain="postgres",
             difficulty=4,
             title="PostgreSQL: ten sam SELECT dwa razy daje różne sumy (V)",
             prompt=(
                 "Transakcja czyta sumę sald, potem coś liczy przez kilka sekund i czyta sumę "
                 "ponownie — wynik jest inny. Poziom izolacji to READ COMMITTED (domyślny), "
                 "a aplikacja nie robi żadnych zapisów. Zespół twierdzi, że „transakcja powinna "
                 "widzieć spójny stan”. Wyjaśnij, co gwarantuje ten poziom i co zrobić, "
                 "żeby sumy były zgodne."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["zatwierdzon", "zatwierdzon", "commit", "zacommitowan"],
                 ["każde polecenie", "kazde polecenie", "każdego polecenia", "kazdego polecenia",
                  "statement", "nowy snapshot", "nową migawk", "nowa migawk"],
                 ["repeatable read", "powtarzaln", "snapshot", "migawk", "serializable"],
                 ["niepowtarzaln", "niepowtarzaln", "phantom", "fant"],
                 ["blokad", "lock", "for share", "emulacj", "poziom izolacji"],
             ]),
             solution=(
                 "READ COMMITTED pokazuje zatwierdzone dane z nowej migawki dla każdego "
                 "polecenia. Zatwierdzone zmiany między SELECT-ami mogą powodować "
                 "niepowtarzalny odczyt i fantomy. REPEATABLE READ zapewnia transakcji "
                 "stały snapshot, więc w tym scenariuszu dwie sumy są zgodne; przy "
                 "SERIALIZABLE należy być gotowym ponowić transakcję po błędzie. "
                 "Inną możliwością jest jedno zapytanie albo odpowiednia blokada tabeli "
                 "SHARE przed pierwszym odczytem, kosztem współbieżności. Same blokady "
                 "wierszy SELECT FOR SHARE nie chronią przed nowymi wierszami i nie "
                 "zapewniają stałej sumy bez dodatkowych założeń."
             ),
             expect="READ COMMITTED daje nowy snapshot na każde polecenie; stały snapshot zapewnia REPEATABLE READ. Blokady wierszy nie wykluczają nowych wierszy.")
]


def fill() -> None:
    register(_T)
