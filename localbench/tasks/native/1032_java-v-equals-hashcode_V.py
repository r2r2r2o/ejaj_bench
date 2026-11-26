"""java-v-equals-hashcode — Java: obiekt znika ze zbioru (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='java-v-equals-hashcode', domain='java',
             difficulty=4,
             tags=[],
             title='Java: obiekt znika ze zbioru (V)',
             prompt='Obiekt wstawiony do HashSet nie daje się znaleźć po zmianie jednego pola. Sprawdzenie zawierania zwraca fałsz. Co jest przyczyną i jaki kontrakt został złamany?',
             max_tokens=950,
             evaluator=must_have([
                 ['hashcode', 'hash code', 'kod mieszaj', 'kod hash'],
                 ['equals'],
                 ['musi być spójny', 'spojny z equals', 'spójny z equals'],
                 ['niemutowaln', 'mutacj', 'mutowaln', 'pol final', 'record'],
             ]),
             solution='HashSet najpierw liczy HASHCODE, żeby wybrać kubełek, a dopiero potem porównuje przez EQUALS wewnątrz kubełka. Jeśli pole uczestniczy w hashCode, to po ZMIANIE obiektu zmienia się jego hash, a obiekt siedzi w kubełku wyliczonym dla starej wartości — szukanie idzie do innego kubełka i nic nie znajduje, choć obiekt w zbiorze jest. To złamanie KONTRAKTU: równa się hashCode dla obiektów równych musi być SPÓJNY z equals, a klucz w strukturze mieszającej musi być NIEMUTOWALNY w zakresie pól użytych w hashCode. Naprawa: klucze niemutowalne (record, klasa z polami final) albo usuwanie i ponowne wstawianie po zmianie. Ten sam problem dotyczy HashMap i kluczy z mutowalnym polem.',
             expect='HashSet najpierw liczy HASHCODE, żeby wybrać kubełek, a dopiero potem porównuje przez EQUALS wewnątrz kubełka.')
]


def fill() -> None:
    register(_T)
