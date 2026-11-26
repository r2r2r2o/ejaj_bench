"""olap-v-filtr-przed-agregacja — OLAP: WHERE vs HAVING i kolejność (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="olap-v-filtr-przed-agregacja", domain="olap", difficulty=4, tags=["statyczna"],
             title="OLAP: WHERE vs HAVING i kolejność (very hard)",
             prompt=(
                 "Zapytanie: `SELECT kraj, SUM(kwota) FROM sprzedaz WHERE rok = 2024 "
                 "GROUP BY kraj HAVING SUM(kwota) > 1000`.\n"
                 "a) W której kolejności silnik je wykonuje i co to znaczy dla wydajności?\n"
                 "b) Co się stanie, jeśli warunek roku przeniesiesz do HAVING?\n"
                 "c) Dlaczego `HAVING kraj = 'PL'` jest złym pomysłem?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["where", "przed grupowaniem", "przed grupowan"],
                 ["having", "po grupowaniu", "po grupowan"],
                 ["nie może", "nie wolno", "błąd", "nie działa", "agregat"],
                 ["szybsz", "szybciej", "wydajniej", "mniej wierszy", "redukuj", "mniej danych"],
                 ["indeks", "sargable", "predykat"],
             ]),
             solution=(
                 'a) Silnik robi WHERE (filtrowanie wierszy) → GROUP BY → HAVING (filtrowanie '
                 'grup) → SELECT. WHERE działa przed grupowaniem, więc odrzuca wiersze '
                 'najwcześniej — dlatego jest SZYBSZY i może korzystać z indeksu.\n'
                 'b) Warunek roku w HAVING filtruje już zagregowane grupy — musiałbyś '
                 'dodać rok do GROUP BY, a i tak przetwarzasz wszystkie lata.\n'
                 'c) `HAVING kraj = ...` działa, ale niepotrzebnie — kraj nie jest '
                 'agregatem, więc należy do WHERE; w HAVING tracisz możliwość użycia '
                 'indeksu i czytelność.'
             ),
             expect="WHERE przed GROUP BY (szybciej, indeks), HAVING po; rok w HAVING = błąd/gorzej.")
]


def fill() -> None:
    register(_T)
