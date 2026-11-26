"""linux-u-swap-a-oom — Linux: proces zabijany mimo wolnej pamięci (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='linux-u-swap-a-oom', domain='linux',
             difficulty=5,
             tags=[],
             title='Linux: proces zabijany mimo wolnej pamięci (U)',
             prompt='Maszyna ma zapas wolnej pamięci, a proces i tak bywa zabijany. W logach widnieje OOM. Jak to możliwe i co sprawdzić?',
             max_tokens=1100,
             evaluator=must_have([
                 ['cgroup', 'grupy kontroln', 'memory.max'],
                 ['jądro uruchamia oom', 'jadro uruchamia oom', 'limit grupy', 'grupy kontrolnej'],
                 ['memory.current', 'memory.events', 'licznik zdarzeń', 'licznik zdarzen'],
                 ['podnieść limit', 'podniesc limit', 'zmniejszyć zużycie', 'zmniejszyc zuzycie'],
             ]),
             solution='Wolna pamięć na poziomie CAŁEJ maszyny nie znaczy, że proces może z niej korzystać: w systemach z CGROUP (kontenery, usługi systemd) obowiązuje LIMIT przypisany do grupy, a nie do hosta. Jeśli proces przekroczy swój limit, jądro uruchamia OOM dla tej grupy — mimo że host ma zapas. Sprawdzenie: limit grupy (memory.max), bieżące ZUŻYCIE (memory.current) i LICZNIK zdarzeń OOM (memory.events), a nie tylko `free` na hoście. Druga oś: SWAP — przy wyczerpaniu limitu i braku swapu jądro nie ma gdzie odłożyć stron. Trzecia: pamięć cache (page cache) jest odzyskiwalna, więc `free` bez kolumny available wprowadza w błąd. Naprawa: podnieść limit grupy albo zmniejszyć zużycie — nie wyłączać OOM killera, bo bez niego system może się zawiesić.')
]


def fill() -> None:
    register(_T)
