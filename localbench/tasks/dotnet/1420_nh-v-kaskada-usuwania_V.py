"""nh-v-kaskada-usuwania — NHibernate: usunięcie rodzica zostawia osierocone wiersze

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-v-kaskada-usuwania", domain="nhibernate", difficulty=4,
             tags=["statyczna"],
             title="NHibernate: usunięcie rodzica zostawia osierocone wiersze",
             prompt=(
                 "Po usunięciu obiektu nadrzędnego w magazynie zostają powiązane wiersze, które "
                 "nie mają już rodzica, a część zapytań zwraca błędy. Wyjaśnij, jak warstwa "
                 "powinna propagować operacje na powiązania i jak to ustawić świadomie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["kaskad", "cascade", "przeniesienie", "propagacj", "operacj na powiązan"],
                 ["usunięci", "usuniec", "delet", "osieroc", "sieroc", " wiszą", "wisza", "wisi"],
                 ["klucz obcy", "ograniczen", "constraint", "integralnośc", "integralnos", "baza", "wymusz"],
                 ["właściciel", "wlasciciel", "silna zależnośc", "silna zaleznosc", "kompozycj", "strong"],
             ]),
             solution=(
                 "Kaskada to decyzja o PROPAGACJI operacji z obiektu nadrzędnego na POWIĄZANE. "
                 "Bez niej usunięcie rodzica zostawia wiersze OSIEROCONE (wiszące), a baza albo "
                 "je odrzuci przez KLUCZ OBCY, albo pozwoli im istnieć. Ustawienie musi wynikać z "
                 "modelu: jeśli obiekt jest CZĘŚCIĄ całości (silna ZALEŻNOŚĆ, kompozycja), "
                 "kaskadowe USUNIĘCIE jest właściwe; jeśli powiązanie jest luźne, lepiej "
                 "wyłączyć kaskadę i świadomie obsłużyć powiązania przed usunięciem. Ważne: "
                 "kaskada działa w pamięci kontekstu, a OGRANICZENIA w samej bazie działają "
                 "niezależnie — dla bezpieczeństwa dane powinny być spójne na poziomie bazy, bo "
                 "aplikacja nie jest jedynym klientem. Nigdy nie zostawiać domyślnego zachowania "
                 "bez decyzji."
             ),
             expect="Kaskada propaguje operacje; osierocone wiersze łamią klucz obcy. Silna zależność kaskaduje, luźna obsługiwana ręcznie.")
]


def fill() -> None:
    register(_T)
