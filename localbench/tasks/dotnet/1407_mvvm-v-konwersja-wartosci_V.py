"""mvvm-v-konwersja-wartosci — MVVM: liczba i data nie przechodzą przez wiązanie

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-v-konwersja-wartosci", domain="mvvm", difficulty=4,
             tags=["statyczna"],
             title="MVVM: liczba i data nie przechodzą przez wiązanie",
             prompt=(
                 "Pole tekstowe ma być powiązane z liczbą i z datą; raz wartość się nie pokazuje, "
                 "raz zapisuje się błędnie, a komunikatu o błędzie nie ma. Wyjaśnij, czego "
                 "brakuje w tym wiązaniu."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["konwersj", "konwersja", "przekształc", "przeksztalc", "konwerter", "format"],
                 ["kultur", "region", "język", "jezyk", "separator", "format daty", "lokaln"],
                 ["błąd", "blad", "nieprawidłow", "nieprawidlow", "odrzuc", "wyjątek", "wyjatek"],
                 ["powiadom", "zgłoś", "zglos", "komunikat", "informacj", "walidacj", "sygnał", "sygnal"],
             ]),
             solution=(
                 "Wiązanie między tekstem a typem wymaga KONWERSJI w obie strony, a domyślna "
                 "konwersja bywa zaskakująca: zależy od KULTURY/REGIONU (SEPARATOR dziesiętny, "
                 "FORMAT DATY), więc ten sam tekst raz jest poprawny, raz nie. Drugi problem: "
                 "gdy konwersja się nie uda, wiązanie po cichu PRZERWUJE — wartość w interfejsie "
                 "zostaje, model się nie zmienia i nie ma żadnego KOMUNIKATU. Rozwiązanie: "
                 "jawny KONWERTER z kontrolą poprawności, który przy niepowodzeniu zgłasza BŁĄD "
                 "do mechanizmu walidacji (albo przynajmniej nie nadpisuje modelu), oraz "
                 "ujednolicona KULTURA dla pól liczbowych i dat. Zasada: każde wiązanie z typem "
                 "innym niż tekst musi mieć świadomą obsługę niepoprawnej wartości; milczenie "
                 "jest najgorszym zachowaniem."
             ),
             expect="Konwersja zależna od kultury, ciche przerwanie wiązania; jawny konwerter zgłaszający błąd walidacji.")
]


def fill() -> None:
    register(_T)
