"""cs-u-wydajnosc-alokacji — C#: GC w pętli na gorącej ścieżce (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cs-u-wydajnosc-alokacji", domain="csharp", difficulty=5, tags=["statyczna"],
             title="C#: GC w pętli na gorącej ścieżce (ultra hard)",
             prompt=(
                 "Serwer HTTP ma wysokie opóźnienia przez GC. Kod tworzy dużo małych obiektów "
                 "w pętli. Zaprojektuj optymalizację i wyjaśnij, na czym polega kompromis."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["Span", "stackalloc", "Memory", "struct", "bez alokacji"],
                 ["ArrayPool", "pula", "pool", "współdzielon", "wspoldzielon", "reuse", "wielokrotn"],
                 ["LOH", "large object heap", "85", "duże obiekty", "duze obiekty"],
                 ["gen0", "gen1", "gen2", "pokolen", "kolekcj", "GC"],
                 ["string", "StringBuilder", "konkatenacj", "interpolacj", "string.Create"],
                 ["kompromis", "czytelno", "ryzyk", "ryzyko", "utrzymani", "złożonoś", "zlozonos"],
             ]),
             solution='Najpierw zmierzyć, potem redukować ALokacje: `Span<T>`/`stackalloc` zamiast tablic na małe bufory, `ArrayPool<T>` zamiast `new` w pętli (obiekty są WIELOKROTNIE używane, ale trzeba je zwracać i czyścić), `struct` zamiast klasy dla małych, krótko żyjących wartości. Kolekcje GC małych obiektów to gen0, przeżywalne trafiają do gen1 i gen2 — im mniej alokacji, tym rzadsza kolekcja. Duże bufory (>85 kB) lądują w LOH i prawie nigdy nie są kompaktowane, dlatego pula jest tam szczególnie ważna. Stringi: `StringBuilder`/`string.Create` zamiast KONKATENACJI i interpolacji w pętli. Kompromis: kod staje się mniej CZYTELNY i trudniejszy w UTRZYMANIU, więc optymalizuj tylko na zmierzonych gorących ścieżkach.',
             expect="Span/ArrayPool/struct, uwaga na LOH (>85 kB), StringBuilder; kompromis = utrzymanie.")
]


def fill() -> None:
    register(_T)
