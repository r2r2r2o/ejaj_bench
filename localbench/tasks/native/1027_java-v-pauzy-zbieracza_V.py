"""java-v-pauzy-zbieracza — Java: aplikacja zamarza na sekundy co jakiś czas

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="java-v-pauzy-zbieracza", domain="java", difficulty=4,
             title="Java: aplikacja zamarza na sekundy co jakiś czas",
             prompt=(
                 "Usługa przetwarza dużo krótkich żądań i co kilkadziesiąt sekund notuje "
                 "wielosekundowe zatrzymanie wszystkich wątków. Wyjaśnij przyczynę i jak "
                 "ograniczyć te pauzy."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pauz", "stop the world", "zatrzyman", "wstrzyman", "przestój", "przestoj"],
                 ["młod", "mlod", "young", "stary", "old", "promocj", "kolektor", "zbieracz"],
                 ["sterta", "heap", "rozmiar", "za mał", "za mal", "próg", "prog"],
                 ["alokacj", "śmieci", "smieci", "garbage", "obiektów na sekund", "obiektow na sekund"],
                 ["kolektor", "g1", "zgc", "shenandoah", "równoległ", "rownolegl", "przyrostow"],
             ]),
             solution=(
                 "To PAUZA zbieracza (stop-the-world): przy pełnym STARYM pokoleniu kolektor musi "
                 "zatrzymać wątki aplikacji. Dwie typowe przyczyny: STERTA jest ZA MAŁA, więc "
                 "obiekty szybko awansują do starego pokolenia (PROMOCJA), oraz aplikacja tworzy "
                 "tak dużo ŚMIECI, że MŁODE pokolenie przepełnia się natychmiast. Środki: zwiększyć "
                 "STERTĘ i młode pokolenie, zmniejszyć ALOKACJE w gorącej ścieżce (ponowne użycie "
                 "buforów, unikanie kopii), oraz wybrać KOLEKTOR projektowany pod krótkie pauzy "
                 "(G1 z celem czasowym, ZGC albo Shenandoah, gdzie część pracy idzie "
                 "RÓWNOLEGLE z aplikacją)."
             ),
             expect="Stop-the-world przy pełnym starym pokoleniu; większa sterta, mniej alokacji, kolektor niskich pauz.")
]


def fill() -> None:
    register(_T)
