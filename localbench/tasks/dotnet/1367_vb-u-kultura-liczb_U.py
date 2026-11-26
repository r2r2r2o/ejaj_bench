"""vb-u-kultura-liczb — VB.NET: parsowanie liczb a ustawienia regionalne

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-u-kultura-liczb", domain="vbnet", tags=["statyczna"], difficulty=5,
             title="VB.NET: parsowanie liczb a ustawienia regionalne",
             prompt=(
                 "Parsowanie liczb działa na twoim komputerze, a u testera z innym ustawieniem "
                 "regionalnym rzuca błąd. Wyjaśnij i popraw."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["culture", "kultur", "locale"],
                 ["invariantculture", "invariant"],
                 ["tryparse", "parse"],
                 ["przecinek", "kropka", "separator dziesiętn"],
                 ["decimal", "double"],
                 ["format", "wyjątek", "błąd"],
             ]),
             solution='Konwersja bez podanej CULTURE korzysta z ustawień bieżącego wątku, a te różnią się separatorem DZIESIĘTNYM i grupowaniem: w jednej kulturze tekst z przecinkiem znaczy półtora, w innej tysiąc pięćset (kropka kontra przecinek). Dlatego tekst zapisany w formacie jednej kultury rzuca FormatException w drugiej. Poprawka: zawsze podawać `CultureInfo.InvariantCulture` przy danych technicznych (pliki, API, baza), a bieżącą kulturę zostawić tylko interfejsowi użytkownika. Do danych pieniężnych używać `Decimal` (a nie `Double`), a parsowanie robić przez `TryParse`, które zamiast wyjątku zwraca `False` i pozwala obsłużyć błąd.',
             expect="Kultura bieżąca psuje separator; InvariantCulture, TryParse, Decimal.")
]


def fill() -> None:
    register(_T)
