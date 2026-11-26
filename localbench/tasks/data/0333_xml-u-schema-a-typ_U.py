"""xml-u-schema-a-typ — XML: walidacja schematem odrzuca poprawny dokument (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='xml-u-schema-a-typ', domain='xml',
             difficulty=5,
             tags=[],
             title='XML: walidacja schematem odrzuca poprawny dokument (U)',
             prompt='Dokument wygląda poprawnie i przechodzi parsowanie, a walidacja schematem kończy się błędem typu. Co najczęściej się nie zgadza i jak to diagnozować?',
             max_tokens=1100,
             evaluator=must_have([
                 ['przestrzeń nazw', 'przestrzen nazw', 'namespace', 'xmlns'],
                 ['kolejnoś', 'kolejnosc', 'sekwencj', 'sequence', 'all'],
                 ['xs:', 'xsd:', 'datatype', 'data w złym formacie'],
                 ['parsowanie mówi', 'parsowanie mowi', 'walidatora', 'oczekiwany typ'],
                 ['dokument jest poprawnie zbudowany', 'poprawnie zbudowany'],
                 ['porównać xmlns', 'porownac xmlns', 'kolejność w sequence', 'kolejnosc w sequence'],
             ]),
             solution='Najczęstsze przyczyny: PRZESTRZEŃ NAZW (NAMESPACE) różni się od oczekiwanej — ta sama nazwa elementu w innym xmlns to inny element, a schemat go nie zna; KOLEJNOŚĆ elementów nie odpowiada definicji (sequence wymaga kolejności, all dopuszcza dowolną); albo TYP wartości nie spełnia definicji typu (np. data w złym formacie, liczba z przecinkiem zamiast kropki). Parsowanie przechodzi, bo dokument jest poprawnie zbudowany, a WALIDACJA sprawdza dodatkowo zgodność ze SCHEMATEM. Diagnostyka: czytać komunikat walidatora — wskazuje element i oczekiwany typ; porównać xmlns w dokumencie i w schemacie; sprawdzić definicję typu i kolejność w sequence. Zasada: parsowanie mówi „to jest XML”, walidacja mówi „to jest ten XML”.')
]


def fill() -> None:
    register(_T)
