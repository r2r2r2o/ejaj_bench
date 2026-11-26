"""llm-u-rag-nie-wystarcza — LLM: wyszukiwanie zwraca dokumenty, a model zmyśla (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='llm-u-rag-nie-wystarcza', domain='llm',
             difficulty=5,
             tags=[],
             title='LLM: wyszukiwanie zwraca dokumenty, a model zmyśla (U)',
             prompt='System RAG wyszukuje właściwe fragmenty, ale model i tak podaje liczby, których w nich nie ma. Jakie są przyczyny i jak ograniczyć to zjawisko?',
             max_tokens=1100,
             evaluator=must_have([
                 ['halucynacj', 'zmyśl', 'zmysl', 'wymyśl', 'wymysl'],
                 ['cytat', 'źródł', 'zrodl', 'odwołanie', 'przypis'],
                 ['nie wiem', 'brak odpowiedzi', 'odmow', 'nie ma w', 'brak danych'],
                 ['prompt', 'instrukcj', 'temperatur', 'sprawdz', 'walidacj'],
             ]),
             solution='Najczęstsza przyczyna: model dostaje fragmenty, ale INSTRUKCJA nie mówi, że wolno mu korzystać wyłącznie z nich — więc uzupełnia luki wiedzą własną i ZMYŚLA. Druga przyczyna: fragmenty nie zawierają pytanej liczby, a model nie jest proszony o przyznanie, że jej BRAK. Trzecia: temperatura i format zachęcają do „ładnej” odpowiedzi zamiast wiernej. Ograniczenia: (1) prompt jawnie zezwalający na odpowiedź „NIE WIEM” i nakaz CITOWANIA fragmentu przy każdym twierdzeniu; (2) walidacja po stronie kodu — sprawdzić, czy liczby z odpowiedzi występują w źródłach, i odrzucić odpowiedź, jeśli nie; (3) niższa TEMPERATURA i wymuszony FORMAT z polem na źródło. Pomaga też podawanie identyfikatorów dokumentów i proszenie o ODCYTOWANIE, nie o streszczenie. Żaden z tych środków nie daje gwarancji, dlatego walidacja po stronie kodu jest obowiązkowa przy liczbach.')
]


def fill() -> None:
    register(_T)
