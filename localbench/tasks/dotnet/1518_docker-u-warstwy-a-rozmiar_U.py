"""docker-u-warstwy-a-rozmiar — Docker: obraz rośnie mimo czyszczenia w tej samej warstwie (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='docker-u-warstwy-a-rozmiar', domain='docker',
             difficulty=5,
             tags=['statyczna'],
             title='Docker: obraz rośnie mimo czyszczenia w tej samej warstwie (U)',
             prompt='Obraz waży gigabajty, choć na końcu usunięto pliki tymczasowe i cache. W tej samej instrukcji pobieranie i czyszczenie. Co decyduje o rozmiarze obrazu?',
             max_tokens=1100,
             evaluator=must_have([
                 ['warstwa', 'warstwy', 'warstw'],
                 ['nie zmniejsza obrazu', 'historii warstw', 'zasłania', 'zaslania'],
                 ['jednej instrukcji', 'rozdzielenie', 'rozdzielenie ich'],
                 ['wieloetapowe', 'artefakty', 'etap budowania'],
             ]),
             solution='Obraz składa się z WARSTW. Plik utworzony i usunięty w jednej instrukcji RUN nie pozostaje w końcowej warstwie tej instrukcji. Natomiast usunięcie pliku pochodzącego z wcześniejszej warstwy nie zmniejsza obrazu: kolejna warstwa go zasłania, ale wcześniejsze dane pozostają. Sprawdź historię warstw, rozmiar obrazu bazowego i pozostałe artefakty. WIELOETAPOWE budowanie pozwala skopiować do obrazu wynikowego tylko potrzebne artefakty zamiast narzędzi budowania.')
]


def fill() -> None:
    register(_T)
