# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=msbuild-h-copy-to-output
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""msbuild-h-copy-to-output — MSBuild: CopyToOutputDirectory (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='msbuild-h-copy-to-output', domain='msbuild', level=4, tags=["edge"],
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
