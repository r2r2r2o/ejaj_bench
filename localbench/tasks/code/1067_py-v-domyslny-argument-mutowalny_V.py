"""py-v-domyslny-argument-mutowalny — Python: wspólny domyślny argument (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='py-v-domyslny-argument-mutowalny', domain='python',
             difficulty=4,
             tags=[],
             title='Python: wspólny domyślny argument (V)',
             prompt='Funkcja dopisuje element do listy przekazanej jako argument domyślny. Pierwsze wywołanie daje jeden element, drugie — dwa, choć lista nie była przekazana. Dlaczego?',
             max_tokens=950,
             # F0420: prompt pyta „dlaczego" — odpowiedź wyjaśniająca nie może
             # wymagać języka naprawy (none/kopia); punktuje mechanizm: obiekt
             # obliczany raz przy definicji + mutacja przeżywająca wywołania.
             evaluator=must_have([
                 ['wspólny obiekt', 'wspólnym obiektem', 'wspólna lista', 'tej samej listy',
                  'ten sam obiekt', 'tego samego obiektu', 'ta sama lista'],
                 ['definicj', 'przy tworzeniu funkcji', 'w nagłówku'],
                 ['między wywołaniami', 'miedzy wywolaniami', 'przeżywa', 'przezywa',
                  'drugie wywołanie', 'dopisanie', 'dopisany', 'drugie widzi', 'przyrasta'],
             ]),
             solution='Argumenty domyślne są obliczane RAZ, przy DEFINICJI funkcji, a nie przy każdym wywołaniu — więc lista utworzona w nagłówku jest JEDNYM, WSPÓLNYM obiektem dla wszystkich wywołań. Dopisanie elementu trwa w niej między wywołaniami, stąd drugie wywołanie widzi już jeden element. Poprawka: jako domyślną wartość podać NONE (albo inny niezmienny znacznik) i wewnątrz funkcji utworzyć NOWĄ listę, gdy argument nie został podany. Ta sama pułapka dotyczy słowników i zbiorów. Warto też nie mutować argumentu przekazanego przez wywołującego, chyba że jest to jawnie udokumentowane.',
             expect='Argumenty domyślne są obliczane RAZ, przy DEFINICJI funkcji, a nie przy każdym wywołaniu — więc lista utworzona w nagłówku jest JEDNYM, WSPÓLNYM obiektem dla wszystkich wywołań.')
]


def fill() -> None:
    register(_T)
