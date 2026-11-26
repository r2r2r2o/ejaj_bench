"""nuget-h-transitive-a-pin — NuGet: zależność przechodnia a przypięcie (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='nuget-h-transitive-a-pin', domain='nuget', difficulty=3, tags=["edge", "statyczna"],
             title='NuGet: zależność przechodnia a przypięcie (H)',
             prompt='Projekt odwołuje się do pakietu A (1.0), który wymaga B (2.0), ale w projekcie jest bezpośrednie odwołanie do B (1.0). Która wersja B zostanie użyta i jak to wymusić?',
             max_tokens=900,
             evaluator=must_have([
                 ['najwyższej wersji', 'najwyzszej wersji', 'wersja 2.0', 'zostanie użyta 2.0', 'zostanie uzyta 2.0'],
                 ['nie przypina', 'nie przypina wersji', 'regułę najwyższej', 'regule najwyzszej'],
                 ['warnings', 'ostrzeżen', 'ostrzez', 'nu1605'],
                 ['central', 'directory.packages', 'pin', 'przypie'],
             ]),
             solution='NuGet stosuje regułę NAJWYŻSZEJ wersji w grafie: jeśli gdziekolwiek w grafie pojawia się B 2.0, zostanie użyta 2.0 — nawet jeśli projekt ma bezpośrednie odwołanie do 1.0, bo bezpośrednie odwołanie NIE przypina wersji na sztywno. Jeśli faktycznie potrzebujesz 1.0, musisz to wymusić jawnie: PackageReference z Version="[1.0.0]” (nawiasy kwadratowe znaczą dokładnie tę wersję), a najlepiej Central Package Management (Directory.Packages.props), gdzie wersja jest zdefiniowana w jednym miejscu dla całego rozwiązania. Ostrzeżenia NU1605 (obniżenie wersji) i NU1608 (wersja poza zakresem) warto traktować jako błędy (TreatWarningsAsErrors). To ta sama rodzina problemów co „diamond dependency” w innych ekosystemach.',
             expect='Wygrywa NAJWYŻSZA wersja w grafie (2.0) — bezpośrednie odwołanie nie przypina wersji. Wymuszenie: [1.0.0] albo Central Package Management.')
]


def fill() -> None:
    register(_T)
