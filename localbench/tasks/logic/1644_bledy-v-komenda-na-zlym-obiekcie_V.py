"""bledy-v-komenda-na-zlym-obiekcie — Błędy: komenda „naprawcza” naprawiła coś innego (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bledy-v-komenda-na-zlym-obiekcie", domain="bledy",
             difficulty=4,
             title="Błędy: komenda „naprawcza” naprawiła coś innego (V)",
             prompt=(
                 "Po awarii zespół uruchomił skrypt naprawczy. Alerty ustały, a problem pozostał "
                 "— teraz widać go tylko w danych. Skrypt nie zgłosił błędu i wypisał „OK: 1 "
                 "rekord zaktualizowany”. Jakie dwie rzeczy poszły nie tak i jak należało to "
                 "wykonać?"
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["rekord", "obiekt", "cel", "warunek", "where", "kryteri"],
                 ["alert", "monitor", "dane"],
                 ["dry-run", "dry run", "podgląd", "podglad", "bez zapisu"],
                 ["kopia", "kopię", "kopie", "kopi", "backup", "snapshot", "zrzut", "odwracaln"],
                 ["weryfikacj", "sprawdz", "sprawdź", "potwierdz", "potwierdź"],
             ]),
             solution=(
                 "Z komunikatu nie wynika, czy jeden rekord był właściwym celem. "
                 "Możliwy jest zły WARUNEK lub właściwy rekord ze zmianą, która "
                 "usunęła ALERT, ale nie naprawiła danych. To hipotezy, nie fakty. "
                 "Przed zmianą należy sprawdzić kryterium, cel i oczekiwaną liczbę rekordów, "
                 "wykonać DRY-RUN i przygotować KOPIĘ; po zmianie potrzebna jest "
                 "WERYFIKACJA danych i pierwotnego problemu niezależnie od alertów."
             ),
             expect="Jednego rekordu nie można uznać za błąd bez oczekiwanego zakresu; "
                    "sprawdzić cel, dry-run, kopię i efekt w danych.")
]


def fill() -> None:
    register(_T)
