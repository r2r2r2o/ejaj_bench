"""orm-u-warstwa-dostepu — ORM: zapytania rozsiane po całej aplikacji

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-u-warstwa-dostepu", domain="orm", difficulty=5,
             tags=["statyczna"],
             title="ORM: zapytania rozsiane po całej aplikacji",
             prompt=(
                 "Zapytania do bazy są budowane w kontrolerach, widokach i usługach, a reguły "
                 "dostępu powtarzają się nierówno. Opisz strukturę warstwy dostępu do danych i "
                 "sposób egzekwowania reguł."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["repozytori", "warstwa dostępu", "bram", "brama", "kontrakt", "usług", "uslug"],
                 ["jedno miejsce", "jednym miejscu", "centraln", "wspóln", "wspoln", "skupion", "zebra"],
                 ["ograniczen", "uprawnie", "warunek dostępu", "filtr uprawnien", "zakres dzierzawcy"],
                 ["atrap", "mock", "bez bazy", "izolacj"],
                 ["zapytań", "zapytan", "sql", "generowan", "optymalizacj", "plan", "wydajnośc", "wydajnosc"],
             ]),
             solution=(
                 "Struktura: KONTRAKT dostępu (REPOZYTORIUM/ BRAMA/ USŁUGA) w jednym miejscu dla "
                 "każdego obszaru danych, a warstwy wyżej nie budują zapytań same. Zysk: REGUŁY "
                 "(filtr uprawnień, zakres dzierżawcy, warunki biznesowe) są w JEDNYM miejscu i "
                 "trudno je ominąć, zapytania można OPTYMALIZOWAĆ i mierzyć PLAN, a TESTY "
                 "podstawiają ATRAPĘ i nie potrzebują bazy. Zagrożenia: warstwa staje się "
                 "„boskim obiektem” z setką metod — dzielić według obszarów zastosowania, nie "
                 "według tabel; wyciekanie typów trwałości do warstw wyższych — zwracać modele "
                 "odczytu; oraz pokusa omijania jej „bo tu wygodniej”, na którą lekarstwem jest "
                 "konwencja i przegląd. Reguły bezpieczeństwa najlepiej egzekwować DWA razy: w "
                 "warstwie (czytelnie) i w bazie (twardo), bo aplikacja nie jest jedynym klientem."
             ),
             expect="Kontrakt dostępu w jednym miejscu, reguły scentralizowane, testy na atrapach; dzielić po zastosowaniu, nie tabeli.")
]


def fill() -> None:
    register(_T)
