"""rozum-u-relacja-nieprzechodnia — Rozumowanie: „wyższy” i relacja, która przechodzi (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rozum-u-relacja-nieprzechodnia", domain="rozumowanie",
             difficulty=5,
             title="Rozumowanie: „wyższy” i relacja, która przechodzi (U)",
             prompt=(
                 "Trzech zawodników porównuje wzrost. Pierwszy mówi: „Drugi jest wyższy ode "
                 "mnie”. Drugi mówi: „Trzeci jest wyższy ode mnie”. Wszyscy mówią prawdę. Kto "
                 "jest najwyższy, a kto najniższy? Uzasadnij, dlaczego wniosek jest pewny, i "
                 "wskaż, gdzie ktoś mógłby się pomylić."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["przechodni", "przechodnioś", "przechodnios"],
                 ["drugi", "drugiego", "środkow", "srodkow"],
                 ["trzeci jest najwyższy", "najwyższy jest trzeci", "trzeci — najwyższy",
                  "trzeci jest wyzszy", "najwyższy trzeci"],
                 ["pierwszy jest najniższy", "najniższy jest pierwszy", "najniższy pierwszy",
                  "pierwszy — najniższy"],
                 ["łańcuch", "lancuch", "połączeni", "polaczeni", "złożeni", "zlozeni", "skład"],
             ]),
             solution=(
                 "Z pierwszego zdania: DRUGI > PIERWSZY. Z drugiego: TRZECI > DRUGI. Sklejenie "
                 "obu daje TRZECI > DRUGI > PIERWSZY, a więc TRZECI JEST NAJWYŻSZY, PIERWSZY "
                 "JEST NAJNIŻSZY, a DRUGI stoi w środku. Wniosek jest pewny, bo relacja „wyższy "
                 "od” jest PRZECHODNIA: jeśli a > b i b > c, to a > c, i to jest właśnie "
                 "własność, która pozwala składać takie ŁAŃCUCHY. Bez niej (np. przy relacji "
                 "„lubi” albo „grał z”) z dwóch zdań nie wynika nic o parze skrajnej — dlatego "
                 "rozpoznanie, z jaką relacją się pracuje, jest pierwszą czynnością, a nie "
                 "ostatnią. Gdzie można się pomylić: (1) ktoś odpowiada „nie da się ustalić”, "
                 "bo myli „wyższy” z relacjami nieprzechodnimi i szuka kontrprzykładu, którego "
                 "tu nie ma; (2) ktoś odwraca zdanie i sadzi, że „drugi wyższy ode mnie” znaczy "
                 "„ja wyższy od drugiego”; (3) ktoś zapomina, że wniosek dotyczy tylko tych "
                 "trzech osób — o czwartej wiemy tyle, że jeśli jest wyższa od trzeciego, to "
                 "jest najwyższa, ale z podanych zdań to nie wynika. Uwaga na nieostrość: "
                 "zdania mówią o parach, które są różne; o relacjach między innymi parami nic "
                 "nie wiadomo, choć przechodniość i tak wymusza porządek łańcucha."
             ),
             expect="Trzeci > drugi > pierwszy: trzeci najwyższy, pierwszy najniższy — bo relacja "
                    "„wyższy” jest przechodnia.")
]


def fill() -> None:
    register(_T)
