"""js-v-pamiec-timery — JavaScript: proces rośnie w pamięci po każdym żądaniu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="js-v-pamiec-timery", domain="javascript", difficulty=4,
             tags=["statyczna"],
             title="JavaScript: proces rośnie w pamięci po każdym żądaniu",
             prompt=(
                 "Serwer po kilkuset żądaniach zużywa coraz więcej pamięci. Wyjaśnij, jaki "
                 "mechanizm utrzymuje obiekty przy życiu w tym środowisku, i wskaż typowe "
                 "miejsce wycieku."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["osiągaln", "osiagaln", "referencj", "odwołan", "odwolan", "korzen", "root"],
                 ["timer", "interwał", "interwal", "settimeout", "setinterval", "cykliczn"],
                 ["nasłuchiwacz", "nasluchiwacz", "listener", "event", "zdarzen", "subskrypcj"],
                 ["zdejmij", "usuń", "usun", "clearinterval", "off", "wyrejestruj", "odepnij"],
                 ["domknięc", "domkniec", "closure", "zakres", "zasięg", "zasieg"],
             ]),
             solution=(
                 "Zbieracz zwalnia to, co jest NIEOSIĄGALNE — więc obiekt ginie tylko wtedy, "
                 "gdy zniknie ostatnie ODNIESIENIE do niego. Życie utrzymują: TIMER, który nie "
                 "został zatrzymany (clearInterval), NASŁUCHIWACZ zdarzeń nie zdjęty po "
                 "zakończeniu obsługi, oraz DOMKNIĘCIE trzymające cały ZAKRES z dużymi danymi. "
                 "Dlatego typowy wyciek to cykliczny INTERWAŁ na żądanie albo subskrypcja bez "
                 "wyrejestrowania — proces, który żyje długo, gromadzi kolejne obiekty. "
                 "Rozwiązanie: każdą rejestrację łączyć z czyszczeniem w miejscu zakończenia "
                 "pracy, trzymać referencje do timerów i zdejmować je jawnie, a w cyklicznych "
                 "zadaniach używać słabych struktur tam, gdzie to wspierane."
             ),
             expect="Osiągalność przez referencje; niezdejmowane timery i nasłuchiwacze trzymają domknięcia.")
]


def fill() -> None:
    register(_T)
