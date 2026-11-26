"""wpf-u-testowanie-modeli-widoku — WPF: logika w widoku i brak testów

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wpf-u-testowanie-modeli-widoku", domain="wpf", difficulty=5,
             tags=["statyczna"],
             title="WPF: logika w widoku i brak testów",
             prompt=(
                 "Zespół nie potrafi przetestować aplikacji, bo logika siedzi w obsłudze zdarzeń "
                 "okien. Opisz, jak to uporządkować, żeby dało się testować bez uruchamiania "
                 "interfejsu."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["model", "viewmodel", "warstw", "wydziel", "oddziel"],
                 ["test", "jednostkow", "sprawdzen", "weryfikacj"],
                 ["interfejs", "uruchamian", "okn", "grafik", "nie zależ", "nie zalez"],
                 ["polecen", "komend", "akcj", "operacj"],
                 ["stan", "właściwośc", "wlasciwosc", "wynik", "asercj"],
             ]),
             solution=(
                 "Wydzielić logikę do MODELU WIDOKU (WARSTWY niezależnej od INTERFEJSU): stan w "
                 "WŁAŚCIWOŚCIACH, akcje jako POLECENIA/KOMENDY, a widok tylko wiąże i wyświetla. "
                 "Wtedy TESTY JEDNOSTKOWE sprawdzają zachowanie bez URUCHAMIANIA okna i bez "
                 "GRAFIKI: ustawia się wejście, wywołuje akcję i porównuje STAN/WYNIK (ASERCJE). "
                 "Warunki powodzenia: model nie odwołuje się do kontrolek, nie tworzy okien i nie "
                 "zależy od wątku interfejsu; zależności (dane, czas, usługi) wstrzykiwane, żeby "
                 "dały się zastąpić w teście. Co dalej: testy samego widoku ograniczyć do nielicznych "
                 "przypadków (wiązania Krytyczne), a resztę pokryć testami logiki. Wniosek: "
                 "testowalność to skutek architektury, a nie narzędzi — dopóki logika jest w "
                 "zdarzeniach okna, żadne narzędzie nie pomoże."
             ),
             expect="Logika w modelu widoku ze stanem i poleceniami, testy jednostkowe bez okna, wstrzykiwane zależności.")
]


def fill() -> None:
    register(_T)
