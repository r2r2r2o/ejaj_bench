# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-record-pattern
# verifier_kind=exec
# execution_requirement=if_cs_compile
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
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""cs-record-pattern — Records i pattern matching

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from localbench.tasks import cs_static, Task, register

def _cs_record_static(text: str, reference: str = '') -> tuple[float, str]:
    # F0501: wzorzec musi być SPAROWANY z właściwą etykietą osi —
    # same cue strukturalne nie wykrywają zamiany X/Y.
    body = text or ''
    base = cs_static(
        required=[r"\brecord\s+Point", r"\bswitch\b", r"=>"],
        required_any=[r"\(\s*0\s*,\s*0\s*\)", r"_", r"p\s+is", r"Point\s*\{"],
    )(text, reference)
    pary = [
        re.search(r'\(\s*0\s*,\s*0\s*\)\s*=>\s*["\']origin["\']', body),
        re.search(r'\(\s*0\s*,\s*_\s*\)\s*=>\s*["\']on Y axis["\']', body),
        re.search(r'\(\s*_\s*,\s*0\s*\)\s*=>\s*["\']on X axis["\']', body),
        re.search(r'_\s*=>\s*["\']other["\']', body),
    ]
    if not all(pary):
        return min(base[0], 0.5), base[1] + ' | wzorzec/etykieta osi niezgodne'
    return base

CS_ONLY = "Zwróć tylko kod C# w bloku ```csharp, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="cs-record-pattern", domain="csharp", level=2, lang="pl",
        title="Records i pattern matching",
        prompt=(
            "Napisz `record` o nazwie `Point(int X, int Y)` oraz metodę `string Describe(Point p)`, "
            "która używa pattern matchingu: (0,0) -> 'origin', (0,_) -> 'on Y axis', (_,0) -> 'on X axis', "
            "w przeciwnym razie 'other'.\n" + CS_ONLY
        ),
        max_tokens=700, kind="cs",
        evaluator=_cs_record_static,
        solution="""
public record Point(int X, int Y);

public static string Describe(Point p) => p switch
{
    (0, 0) => "origin",
    (0, _) => "on Y axis",
    (_, 0) => "on X axis",
    _ => "other",
};
""",
        expect="""
public record Point(int X, int Y);

public static string Describe(Point p) => p switch
{
    (0, 0) => "origin",
    (0, _) => "on Y axis",
    (_, 0) => "on X axis",
    _ => "other",
};
""",
    )
]


def fill() -> None:
    register(_T)
