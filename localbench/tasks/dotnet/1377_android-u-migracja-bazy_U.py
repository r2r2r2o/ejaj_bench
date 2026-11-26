"""android-u-migracja-bazy — Android: migracja bazy bez utraty danych użytkownika

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-u-migracja-bazy", domain="android", difficulty=5,
             tags=["statyczna"],
             title="Android: migracja bazy bez utraty danych użytkownika",
             prompt=(
                 "Wydajesz nową wersję z dwiema zmianami schematu bazy lokalnej. Opisz procedurę "
                 "migracji, zabezpieczenie przed utratą danych i strategię wycofania."
             ),
             max_tokens=800,
             evaluator=must_have([
                 # treść zawiera „wersję", „migrację" i „wycofanie" — punkt musi wymagać
                 # KONKRETU: numeru wersji, jawnego SQL, testu, kopii, migracji odwrotnej
                 ["numer wersji", "podniesc wersj", "podnieść wersję", "room", "version = ",
                  "sqlliteopenhelper", "onupgrade", "user_version"],
                 ["alter", "przebudow", "kopiowan", "jawny sql", "create table", "sql"],
                 ["test migracj", "migrationtest", "testach", "testy migracji", "test jednostkowy"],
                 ["kopia", "kopię", "backup", "eksport", "przed migracj", "export"],
                 ["migracja odwrotn", "migrację odwrotn", "rollback", "przywroc", "przywróć",
                  "fallback", "downgrade"],
             ]),
             solution=(
                 "Procedura: podnieść WERSJĘ bazy i dodać MIGRACJĘ z jawnym SQL (ALTER albo "
                 "PRZEBUDOWA tabeli z KOPIOWANIEM danych). Bezpieczeństwo: (1) TEST MIGRACJI w "
                 "testach — schemat po migracji musi się zgadzać z oczekiwanym; (2) KOPIA/EXPORT "
                 "bazy przed migracją, żeby móc odtworzyć dane; (3) migracje rób przyrostowo i "
                 "idempotentnie. Wycofanie: nowa migracja odwrotna (ROLLBACK) plus mechanizm "
                 "PRZYWRÓCENIA z kopii, gdy migracja padnie w połowie — transakcja nie zawsze "
                 "wystarcza przy przebudowie tabeli."
             ),
             expect="Wersja schematu i migracje, testy migracji, kopia przed, rollback.")
]


def fill() -> None:
    register(_T)
