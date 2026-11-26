"""ps-v-transkrypcja-i-audyt — PowerShell: odtworzenie przebiegu skryptu po fakcie

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ps-v-transkrypcja-i-audyt", domain="powershell", difficulty=4,
             tags=["statyczna"],
             title="PowerShell: odtworzenie przebiegu skryptu po fakcie",
             prompt=(
                 "Po incydencie zespół nie potrafi odtworzyć, co dokładnie zrobił skrypt na "
                 "serwerze. Opisz, co trzeba rejestrować i jak gromadzić zapisy, żeby nie "
                 "zapełniły dysku i były wiarygodne."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["transkrypcj", "transcript", "zapis sesji", "dziennik", "log"],
                 ["kto", "kiedy", "parametr", "wejści", "wejsc", "kontekst", "wywołując"],
                 ["wyjści", "wyjsc", "strumien", "błąd", "blad", "wynik", "kod wyjścia", "kod wyjscia"],
                 ["wersjonowan", "centraln", "zbiorcz", "agregacj", "wysyłk", "wysylk", "rotacj", "przechowywan"],
             ]),
             solution=(
                 "Rejestrować trzeba: TRANSKRYPCJĘ sesji albo DZIENNIK zdarzeń (nie tylko "
                 "komunikaty wypisywane ręcznie), KTO uruchomił, KIEDY, z jakimi PARAMETRAMI i "
                 "WEJŚCIEM oraz w jakim KONTEKŚCIE (maszyna, konto, wersja skryptu), a także "
                 "WYJŚCIE, STRUMIEŃ błędów i końcowy KOD WYJŚCIA. Gromadzenie: zapisy "
                 "WYSYŁAĆ do CENTRALNEGO, ZBIORCZEGO miejsca (AGREGACJA), z WERSJONOWANIEM "
                 "skryptów w tym samym systemie, żeby zapis wskazywał konkretną wersję, oraz z "
                 "ROTACJĄ i limitem PRZECHOWYWANIA, bo lokalne pliki bez rotacji zapełnią dysk i "
                 "stracą wartość. Wiarygodność: zapisy poza kontrolą operatora, znacznik czasu z "
                 "jednego źródła, a najlepiej pisanie do systemu, którego zwykły skrypt nie może "
                 "edytować."
             ),
             expect="Transkrypcja, kto/kiedy/parametry/kod wyjścia; centralna agregacja, rotacja i wersjonowanie.")
]


def fill() -> None:
    register(_T)
