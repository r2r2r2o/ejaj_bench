"""cs-v-record-vs-klasa — C#: `record` a równość i mutowalność (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="cs-v-record-vs-klasa", domain="csharp", difficulty=4, tags=["statyczna"],
             title="C#: `record` a równość i mutowalność (very hard)",
             prompt=(
                 "Zamieniono klasę na `record`, ale słownik przestał działać: dwa obiekty "
                 "o tych samych danych trafiają do osobnych wpisów. Wyjaśnij."
             ),
             max_tokens=1050,
             # F0515: równość rekordu jest PŁYTKA dla pól referencyjnych —
             # identyczne tablice to różne wpisy. Trzy kontrastujące mechanizmy.
             evaluator=reject_specific_claim(must_have([
                 ["wartościow", "wartosciow", "strukturaln", "strukturalne", "po zawartości", "po zawartosci"],
                 ["GetHashCode", "Equals", "hash", "hashcode"],
                 ["płytk", "plytk", "tablic", "array", "referencyjna równość pól",
                  "referencyjna rownosc pol", "referencje pól", "referencje pol"],
             ]), ["wszystkich pól", "wszystkich pol", "zawsze po zawartości",
                   "zawsze po zawartosci", "pełna strukturalna", "pelna strukturalna"]),
             solution=(
                 "`record` ma WARTOŚCIOWĄ (strukturalną) równość — `Equals` i `GetHashCode` "
                 "liczą się z pól, a nie z tożsamości referencji. Ale dla pól SKALARNYCH to "
                 "porównanie po wartości, a dla pól REFERENCYJNYCH (np. TABLIC) równość jest "
                 "PŁYTKA: dwie identycznie wyglądające tablice to różne referencje, więc "
                 "obiekty o tych samych danych dostają różne HASH-e i trafiają do osobnych "
                 "wpisów słownika. Osobny mechanizm: MUTACJA KLUCZA po wstawieniu (zmiana "
                 "pola) też zmienia hash i wpis znika z indeksu — dlatego klucze robi się "
                 "NIEMUTOWALNE (`init`, `with`)."
             ),
             expect="record ma równość strukturalną (pola); mutowalny klucz psuje hash w słowniku.")
]


def fill() -> None:
    register(_T)
