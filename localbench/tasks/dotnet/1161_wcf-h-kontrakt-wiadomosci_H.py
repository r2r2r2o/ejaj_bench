"""wcf-h-kontrakt-wiadomosci — WCF: kontrakt komunikatu a serializacja (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wcf-h-kontrakt-wiadomosci', domain='wcf', difficulty=3, tags=["edge", "statyczna"],
             title='WCF: kontrakt komunikatu a serializacja (H)',
             prompt='Serwis WCF zwraca obiekt z prywatnym polem — klient go nie widzi, choć pole ma wartość. Jaki mechanizm o tym decyduje?',
             max_tokens=900,
             evaluator=must_have([
                 ['datacontract', 'datamember', 'kontrakt danych'],
                 ['publiczn', 'wlasciwosc', 'właściwości', 'propercj'],
                 ['serializacj', 'serializow'],
                 ['xmlserializer', 'datacontractserializer', 'atrybut'],
             ]),
             solution='Domyślnym serializatorem WCF jest DataContractSerializer, który bierze pod uwagę WYŁĄCZNIE to, co jest oznaczone [DataMember] w typie z [DataContract] — a gdy atrybutów nie ma, stosuje regułę „publiczne pola i właściwości”. PRYWATNE pole nie ma [DataMember], więc nie trafia do komunikatu — nawet jeśli w obiekcie ma wartość. Naprawa: dodaj [DataMember] (klasa musi mieć [DataContract]) albo udostępnij wartość przez publiczną właściwość. Druga strona: [DataMember] można nadać polu prywatnemu — wtedy jest serializowane, choć nie jest widoczne w kodzie klienta. Uwaga na XmlSerializer (używany przy [XmlSerializerFormat] i w starych usługach ASMX): on serializuje tylko PUBLICZNE składowe i ignoruje [DataMember]. Reguła: kontrakt danych to osobna decyzja od widoczności w C#.',
             expect='DataContractSerializer serializuje tylko [DataMember] (a bez atrybutów — publiczne składowe). Prywatne pole bez atrybutu nie wejdzie do komunikatu; dodaj [DataMember].')
]


def fill() -> None:
    register(_T)
