"""msbuild-h-copy-to-output — MSBuild: CopyToOutputDirectory (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='msbuild-h-copy-to-output', domain='msbuild', difficulty=3, tags=["edge"],
             title='MSBuild: CopyToOutputDirectory (H)',
             prompt='Plik dodany do projektu z CopyToOutputDirectory=PreserveNewest nie trafia do katalogu wyjściowego aplikacji publikowanej jako single-file. Dlaczego?',
             max_tokens=900,
             evaluator=must_have([
                 ['inny potok', 'potok publish', 'przy publikacji decyduje', 'publish to inny'],
                 ['wbudowan', 'zasob', 'embedded', 'include'],
                 ['content', 'none', 'kopiowan'],
                 ['copytopublishdirectory', 'excludefromsinglefile', 'rozpakowuje', 'appcontext.basedirectory'],
             ]),
             solution='PUBLISH to inny potok niż BUILD: CopyToOutputDirectory kopiuje plik do bin/ przy zwykłej kompilacji, ale przy publikacji single-file decyduje lista elementów uwzględnianych w pakiecie. Plik musi być w grupie CONTENT (albo RESOURCE) z metadanymi CopyToPublishDirectory=PreserveNewest (a nie tylko CopyToOutputDirectory). Do tego single-file pakuje wszystko w jeden plik wykonywalny i domyślnie ROZPAKOWUJE zasoby do katalogu tymczasowego w czasie działania — ścieżka AppContext.BaseDirectory wskazuje wtedy na katalog rozpakowania, a nie na katalog, w którym leży exe. Naprawa: dla danych, które muszą leżeć OBOK aplikacji, użyj ExcludeFromSingleFile=true; dla danych tylko do odczytu — osadź je jako ZASÓB (embedded resource).',
             expect='Publish rządzi się CopyToPublishDirectory; single-file pakuje content do środka. Użyj CopyToPublishDirectory=PreserveNewest albo ExcludeFromSingleFile=true.')
]


def fill() -> None:
    register(_T)
