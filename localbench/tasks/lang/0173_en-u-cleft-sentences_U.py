"""en-u-cleft-sentences — English: cleft sentences and emphasis (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.cleft_review import cleft

_T: list[Task] = [
    Task(key='en-u-cleft-sentences', domain='angielski',
             difficulty=5,
             tags=[],
             title='English: cleft sentences and emphasis (U)',
             prompt='Rewrite: „The manager approved the budget.” — putting emphasis on the manager, then on the budget. Explain what changes and why.',
             max_tokens=1100,
             evaluator=cleft,
             solution='Emphasis on the manager: „It was the MANAGER who approved the budget.” Emphasis on the budget: „It was the BUDGET that the manager approved.” Both are CLEFT sentences: they split one clause into two, putting the focused element after „it was” and the rest in a relative clause. What changes is only the information STRUCTURE — what the sentence presents as new or contrastive. The proposition DOES NOT CHANGE: in both cases, and in the original, the manager approved the budget. A third option, a WHAT-cleft, puts the focus on the action: „What the manager approved was the budget.” In Polish: szyk zdania i konstrukcja z „to” pełnią tę samą rolę co angielska kolejność członów.')
]


def fill() -> None:
    register(_T)
