"""wzorce-v-fabryka-i-wspoldzielony-singleton — Wzorce: fabryka zwraca ten sam obiekt pod dwoma nazwami (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wzorce-v-fabryka-i-wspoldzielony-singleton", domain="wzorce",
             difficulty=4,
             title="Wzorce: fabryka zwraca ten sam obiekt pod dwoma nazwami (V)",
             prompt=(
                 "Aplikacja ma fabrykę tworzącą „nowe” połączenia do bazy według nazwy. Testy "
                 "przechodzą, ale na produkcji dwie różne nazwy obsługują tę samą sesję: "
                 "zamknięcie jednego połączenia psuje drugie, a transakcje zaczynają się "
                 "przeplatać. Fabryka korzysta z rejestru instancji (cache) zamiast tworzyć "
                 "obiekty. Co poszło nie tak i jak naprawić to w obu miejscach?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["współdziel", "wspoldziel", "ten sam obiekt", "ta sama instancj", "jedna instancj",
                  "jednego obiektu"],
                 ["stan", "stanów", "stanu", "wspólny stan", "wspolny stan", "mutowaln"],
                 ["zakres", "scope", "per-request", "na żądanie", "na zadanie", "cykl życia",
                  "cykl zycia"],
                 ["kontrakt", "umow", "umowę", "gwarancj", "zakłada", "dokumentacj"],
                 ["nowe", "śwież", "swiez", "tworzy", "utwórz", "utworz"],
             ]),
             solution=(
                 "Fabryka obiecała w nazwie tworzenie NOWYCH obiektów, a zwraca WSPÓŁDZIELONE "
                 "instancje z rejestru (cache). Dwie nazwy wskazują TEN SAM OBIEKT, więc "
                 "zamknięcie połączenia przez pierwszego klienta psuje drugiego, a transakcje "
                 "przeplatają się, bo oba „połączenia” to jedna sesja ze WSPÓLNYM STANEM. To "
                 "złamanie KONTRAKTU fabryki: jeśli metoda nazywa się `UtwórzPołączenie`, "
                 "wołający ma prawo ZAKŁADAĆ, że dostaje świeży obiekt, który może zamknąć. "
                 "Testy nie wykryły problemu, bo działały sekwencyjnie i każdy zamykał wszystko "
                 "na końcu — współdzielenie nie miało jak zaboleć. Dwa poziomy naprawy: "
                 "(1) fabryka powinna respektować kontrakt i tworzyć NOWY obiekt (albo jawnie "
                 "zwracać z puli z jasną umową, że obiekt trzeba oddać, nie zamykać); "
                 "(2) cykl życia obiektów zależnych powinien być związany z ZAKRESEM (SCOPE) — "
                 "w aplikacjach webowych połączenie żyje tyle co ŻĄDANIE, nie tyle co proces. "
                 "Wzorzec „singleton w rejestrze” jest poprawny wyłącznie dla obiektów "
                 "NIEMUTOWALNYCH albo takich, które naprawdę mają być wspólne (konfiguracja, "
                 "logger, klient HTTP bez stanu). Reguła: wspólny obiekt i wspólny STAN to dwie "
                 "różne decyzje; jeśli obiekt ma stan (sesja, transakcja, bufor), nie wolno go "
                 "współdzielić przez przypadek."
             ),
             expect="Fabryka złamała kontrakt: współdzieli instancję i stan. Tworzyć nowe obiekty "
                    "lub wiązać cykl życia z zakresem.")
]


def fill() -> None:
    register(_T)
