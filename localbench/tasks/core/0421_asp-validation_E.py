# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=asp-validation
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
"""asp-validation — ASP.NET Core: walidacja modelu

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from localbench.tasks import cs_static, Task, register

def _asp_validation(text: str, reference: str = '') -> tuple[float, str]:
    # F0509: w rekordzie pozycyjnym metadata pochodzą z parametrów
    # konstruktora — atrybuty muszą celować w parametry ([param:]),
    # nie we właściwości ([property:] nie egzekwuje limitów).
    body = text or ''
    base = cs_static(
        required=[r"Required", r"EmailAddress", r"Range\s*\(\s*18\s*,\s*120\s*\)",
                  r"StringLength\s*\(\s*50", r"MinimumLength\s*=\s*2",
                  r"record\s+CreateUserDto"],
        required_any=[r"400|BadRequest", r"ModelState"],
    )(text, reference)
    if re.search(r'\[property\s*:', body, re.I) is not None:
        return min(base[0], 0.5), base[1] + ' | [property:] nie waliduje rekordu pozycyjnego'
    if re.search(r'\[param\s*:', body, re.I) is None:
        return min(base[0], 0.5), base[1] + ' | brak atrybutów na parametrach ([param:])'
    return base

_T: list[Task] = [
    Task(
        key="asp-validation", domain="csharp", level=2, lang="pl",
        title="ASP.NET Core: walidacja modelu",
        prompt=(
            "Napisz rekord `CreateUserDto` z walidacją DataAnnotations: `Email` wymagany i poprawny format, "
            "`Age` w zakresie 18-120, `Name` o długości 2-50. Wyjaśnij, dlaczego `[ApiController]` "
            "automatycznie zwraca 400.\nZwróć tylko kod w ```csharp + jedno zdanie wyjaśnienia."
        ),
        max_tokens=1000, kind="cs",
        evaluator=_asp_validation,
        solution="""
public record CreateUserDto(
    [param: Required, EmailAddress] string Email,
    [param: Range(18, 120)] int Age,
    [param: StringLength(50, MinimumLength = 2)] string Name);
// Atrybuty celują w PARAMETRY — w rekordzie pozycyjnym to z nich
// MVC bierze metadata; celowanie we właściwości nie wyegzekwowałoby limitów.
// [ApiController] automatycznie sprawdza ModelState i zwraca 400 ze szczegółami błędów.
""",
        expect="""
public record CreateUserDto(
    [param: Required, EmailAddress] string Email,
    [param: Range(18, 120)] int Age,
    [param: StringLength(50, MinimumLength = 2)] string Name);
// Atrybuty celują w PARAMETRY — w rekordzie pozycyjnym to z nich
// MVC bierze metadata; celowanie we właściwości nie wyegzekwowałoby limitów.
// [ApiController] automatycznie sprawdza ModelState i zwraca 400 ze szczegółami błędów.
""",
    )
]


def fill() -> None:
    register(_T)
