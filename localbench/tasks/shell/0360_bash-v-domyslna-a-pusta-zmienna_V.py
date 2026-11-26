"""bash-v-domyslna-a-pusta-zmienna — Bash: `${x:-y}` a `${x-y}` (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='bash-v-domyslna-a-pusta-zmienna', domain='bash',
             difficulty=4,
             tags=[],
             title='Bash: `${x:-y}` a `${x-y}` (V)',
             prompt='Skrypt ma użyć wartości domyślnej, gdy zmienna jest pusta. W jednym miejscu działa, w innym nie. Wyjaśnij różnicę między dwoma wariantami rozszerzenia i kiedy który stosować.',
             max_tokens=950,
             evaluator=must_have([
                 ['nieustawion', 'nie jest ustawion', 'brak ustawienia'],
                 [':-'],
                 ['-}', '${x-y', 'bez dwukropka', 'bez okrężnego', 'bez okreznego'],
                 ['wartość zastępcz', 'wartosc zastepcz', 'fallback', 'podstawia'],
             ]),
             solution='Wariant z dwukropkiem `${x:-y}` podstawia DOMYŚLNĄ wartość w dwóch przypadkach: gdy x jest NIEUSTAWIONA albo gdy jest PUSTA. Wariant bez dwukropka `${x-y}` reaguje tylko na brak ustawienia — jeśli x istnieje i jest pustym napisem, wynikiem będzie pusty napis, a nie wartość zastępcza. To wyjaśnia różnicę w działaniu: przy `x=""` pierwszy wariant da y, drugi da nic. Do wartości domyślnych prawie zawsze chodzi o `${x:-y}`. Wariant `-` bez dwukropka przydaje się, gdy pusta wartość jest świadomą decyzją użytkownika i nie wolno jej nadpisywać. Analogicznie `${x:=y}` dodatkowo przypisuje wartość do zmiennej.',
             expect='Wariant z dwukropkiem `${x:-y}` podstawia DOMYŚLNĄ wartość w dwóch przypadkach: gdy x jest NIEUSTAWIONA albo gdy jest PUSTA.')
]


def fill() -> None:
    register(_T)
