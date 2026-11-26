"""ml-h-powtorzenia-zbioru — ML: wynik 99% na zbiorze z duplikatami

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ml-h-powtorzenia-zbioru", domain="ml", difficulty=3,
             tags=["edge", "statyczna"],
             title="ML: wynik 99% na zbiorze z duplikatami",
             prompt=(
                 "Zbiór danych zawiera wiele niemal identycznych rekordów, a model osiąga wynik "
                 "bliski doskonałości, którego nie potwierdza świeżo zebrane dane. Wyjaśnij "
                 "mechanizm i jak przygotować części zbioru."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["kopi", "duplikat", "powtórzen", "powtorzen", "te sam", "niemal identyczn", "blisk"],
                 ["przeciek", "wyciek", "leak", "przenik", "przedostan", "trafi do ucząc", "uczyc", "trening"],
                 ["grup", "klastr", "podobn", "grupow", "grupuj", "cał", "cala"],
                 ["podział", "podzial", "testow", "walidacj", "odłóż", "odloz", "osobn"],
             ]),
             solution=(
                 "Jeśli niemal identyczne rekordy trafią i do części uczącej, i do testowej, model "
                 "nie tyle się uczy, ile ROZPOZNAJE ZNANE PRZYKŁADY — wynik jest zawyżony przez "
                 "PRZECIEK KOPII. Zbiór testowy przestaje mierzyć uogólnianie. Postępowanie: (1) "
                 "wykryć i scalić DUPLIKATY; (2) przy wariantach tych samych obiektów (ten sam "
                 "klient, ten sam pacjent, kolejne zdjęcia) dzielić po GRUPACH, tak żeby cała "
                 "grupa trafiła w całości do jednej części; (3) dopiero potem podział na części "
                 "uczącą, walidacyjną i TESTOWĄ. Test: jeśli po usunięciu duplikatów wynik spada "
                 "o dziesiątki punktów, podział był przeciekowy, nie model był dobry."
             ),
             expect="Kopie w części uczącej i testowej zawyżają wynik; dzielić po grupach i usuwać duplikaty.")
]


def fill() -> None:
    register(_T)
