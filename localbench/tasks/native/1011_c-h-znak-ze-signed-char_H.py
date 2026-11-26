"""c-h-znak-ze-signed-char — C: znak a zakres char (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='c-h-znak-ze-signed-char', domain='c', difficulty=3, tags=["edge"],
             title='C: znak a zakres char (H)',
             prompt='Program wczytuje bajty do char i porównuje z 200. Na jednej platformie działa, na innej nie. Dlaczego?',
             max_tokens=900,
             evaluator=must_have([
                 ['signed', 'unsigned', 'znakiem', 'znakow'],
                 ['zakres', 'przekroczen', 'overflow', 'zawija'],
                 ['unsigned char', 'uint8_t', 'stdint'],
                 ['w implementacji', 'od implementacji', '−56', '-56', 'zawinięcie'],
             ]),
             solution='W C char jest typem ZALEŻNYM OD IMPLEMENTACJI: na x86 w GCC/MSVC jest zwykle SIGNED (zakres −128…127), a na ARM bywa UNSIGNED (0…255). Wartość 200 nie mieści się w zakresie signed char — przy przypisaniu z liczby całkowitej dostajesz −56 (albo zawinięcie), więc porównanie z 200 daje fałsz. Poprawne rozwiązanie: do bajtów używaj unsigned char albo uint8_t z <stdint.h>, a do porównań rzutuj jawnie. Uwaga druga: getchar() i fgetc() zwracają int, nie char — właśnie po to, żeby odróżnić EOF (−1) od bajtu 0xFF. Trzecia pułapka: w printf znak typu char bywa promowany do int ze znakiem, więc %d wypisze −56, a %u — 4294967240. Reguła: bajty to unsigned char, znaki tekstu to char, a wynik funkcji czytającej — int.',
             expect='char ma znak zależny od platformy: 200 nie mieści się w signed char. Do bajtów używaj unsigned char/uint8_t, a wynik getchar() trzymaj w int.')
]


def fill() -> None:
    register(_T)
