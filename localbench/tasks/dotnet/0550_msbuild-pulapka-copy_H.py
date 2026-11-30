# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=msbuild-pulapka-copy
# verifier_kind=consistency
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""msbuild-pulapka-copy — Edge case: plik danych nie trafia do output

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="msbuild-pulapka-copy", domain="msbuild", level=4, lang="pl", tags=["edge"],
         title="Edge case: plik danych nie trafia do output",
         prompt=("Plik `dane.json` jest w projekcie z `Copy To Output Directory = Do not copy`. Aplikacja działa "
                 "w Debug z IDE, a po `dotnet publish` rzuca FileNotFound. Dlaczego i jak naprawić (XML)? "
                 "Podaj 2 rozwiązania."),
         max_tokens=1150,
         evaluator=kw([("przyczyna", ["nie kopiuje", "nie trafia", "do not copy", "brak w output", "working directory",
                                      "nie jest kopiowan", "nie ma go w", "nie zostaje skopiowan"]),
                       ("copy always/preserve", ["copytooutputdirectory", "preservenewest", "always"]),
                       ("content/embedded", ["<content", "embeddedresource", "content include"])]),
         expect="Plik nie jest kopiowany do katalogu wyjściowego — w IDE działa, bo katalog roboczy to katalog "
                "projektu, a po publish go nie ma. Rozwiązania: `<None Update=\"dane.json\">` z "
                "`<CopyToOutputDirectory>PreserveNewest</CopyToOutputDirectory>`, albo `<EmbeddedResource>` "
                "(i czytanie z zasobów) / `<Content Include=... CopyToOutputDirectory=...>`.")
]


def fill() -> None:
    register(_T)
