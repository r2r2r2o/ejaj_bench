"""wniosk-h-blad-podzialu — Wnioskowanie: zespół jest szybki, więc każdy jest szybki (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wniosk-h-blad-podzialu", domain="wnioskowanie",
             difficulty=3, tags=["edge"],
             title="Wnioskowanie: zespół jest szybki, więc każdy jest szybki (H)",
             prompt=(
                 "Zespół developerski dostarcza zadania średnio w 2 dni. Menedżer wnioskuje: "
                 "„każde zadanie zajmuje 2 dni, więc przydzielę zadania pojedynczo i policzę "
                 "czas tak samo”. Gdzie jest błąd i jak nazywa się to rozumowanie?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["podział", "podzialu", "podzial", "ze zbioru na", "całości na część",
                  "calosci na czesc"],
                 ["średni", "sredni", "średnia", "przeciętn", "przecietn"],
                 ["rozrzut", "zróżnicowan", "zroznicowan", "wahani", "odchylen", "różn", "rozna"],
                 ["ekologiczn", "ekologiczny", "uśrednien", "usrednien", "agregacj"],
                 ["pojedyncz", "jednostk", "konkretn", "indywidualn"],
             ]),
             solution=(
                 "To BŁĄD PODZIAŁU — przenoszenie własności ZE ZBIORU NA JEGO CZĘŚĆ (odwrotność "
                 "błędu złożenia). ŚREDNIA zespołu 2 dni nie mówi, ile trwa POJEDYNCZE zadanie: "
                 "średnia może wynikać z tego, że jedno zadanie trwało 3 tygodnie, a dziesięć "
                 "skończyło się w kilka godzin. Rozkład czasu zadań jest zwykle silnie "
                 "asymetryczny, więc wartość ŚREDNIA jest zawyżona przez ogon, a mediana i "
                 "typowanie po JEDNOSTCE dają zupełnie inne liczby. Dodatkowo czas zespołu zależy "
                 "od liczby osób i pracy równoległej: dziesięć zadań w 2 dni to nie to samo co "
                 "każde zadanie po 2 dni. W statystyce ten sam błąd nazywa się błędem "
                 "EKOLOGICZNYM (wnioskowanie o jednostkach z AGREGACJI) i jest źródłem "
                 "największych pomyłek w analizach grupowych — np. „średnia krajowa pensja” nie "
                 "opisuje żadnej KONKRETNEJ osoby. Poprawna odpowiedź: policzyć rozkład czasów "
                 "pojedynczych zadań (medianę, percentyle), a nie ŚREDNIĄ zespołu, i sprawdzić "
                 "ZRÓŻNICOWANIE oraz ROZRZUT, zanim wyciągnie się wniosek o jednostce."
             ),
             expect="Błąd podziału / ekologiczny: średnia zespołu nie opisuje pojedynczego zadania; "
                    "potrzebny rozkład, mediana i rozrzut.")
]


def fill() -> None:
    register(_T)
