"""docker-v-arg-a-env — Docker: `ARG` nie jest widoczny w kontenerze (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='docker-v-arg-a-env', domain='docker',
             difficulty=4,
             tags=['statyczna'],
             title='Docker: `ARG` nie jest widoczny w kontenerze (V)',
             prompt='Wartość przekazana podczas budowania jest dostępna w instrukcji budowania, a w uruchomionym kontenerze już jej nie ma. Co to za różnica i jak ją przenieść?',
             max_tokens=950,
             evaluator=must_have([
                 ['istnieje tylko', 'tylko w czasie'],
                 ['env'],
                 ['przenieść do env', 'przeniesc do env', 'przenieść'],
                 ['środowiska uruchomionego', 'srodowiska uruchomionego', 'w obu fazach'],
             ]),
             solution='ARG istnieje TYLKO w czasie BUDOWANIA obrazu — nie trafia do środowiska uruchomionego kontenera i nie jest zapisany jako zmienna środowiskowa. Aby wartość była dostępna w kontenerze, trzeba ją przenieść do ENV (albo ustawić na stałe w obrazie). Odwrotnie: ENV jest widoczne w obu fazach. Uwaga bezpieczeństwa: ARG nie jest dobrym miejscem na sekrety, bo wartość budowania zostaje w historii obrazu — lepiej używać sekretów budowania. Druga uwaga: ARG z wartością domyślną obowiązuje, gdy nie podano innej, a ENV nadpisuje wartość z ARG dopiero po jej przypisaniu.',
             expect='ARG istnieje TYLKO w czasie BUDOWANIA obrazu — nie trafia do środowiska uruchomionego kontenera i nie jest zapisany jako zmienna środowiskowa.')
]


def fill() -> None:
    register(_T)
