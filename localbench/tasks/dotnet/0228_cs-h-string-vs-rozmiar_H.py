# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-h-string-vs-rozmiar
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
"""cs-h-string-vs-rozmiar — C#: `Length` a liczba znaków (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="cs-h-string-vs-rozmiar", domain="csharp", level=4, tags=["edge", "statyczna"],
             title="C#: `Length` a liczba znaków (hard)",
             prompt=(
                 "Walidacja odrzuca tekst z emoji, bo `tekst.Length` jest większe niż limit, "
                 "choć użytkownik widzi krótki tekst. Wyjaśnij przyczynę i poprawne rozwiązanie."
             ),
             max_tokens=500,
             # F0513: Rune liczy skalary Unicode, nie widoczne znaki — złożone
             # emoji to kilka runów w jednym grafemie. Tylko StringInfo/grafemy.
             evaluator=reject_specific_claim(must_have([
                 ["utf-16", "utf16", "jednostk", "code unit", "16 bit"],
                 ["surrogat", "parę zastępczą", "pare zastepcza", "poza bmp"],
                 ["graphem", "grapheme", "element graficzn", "StringInfo", "text element"],
                 ["StringInfo", "GetTextElementEnumerator", "StringInfo.LengthInTextElements"],
             ]), ["licząc runy", "liczac runy", "policz runy", "wyliczyć runy",
                   "Rune to jeden znak", "każdy Rune to"]),
             solution=(
                 "`string.Length` liczy JEDNOSTKI UTF-16 (code units), nie znaki widoczne dla "
                 "użytkownika. Znak spoza BMP (np. emoji) zajmuje parę SURROGATÓW, czyli dwa "
                 "`char`. Poprawnie liczyć ELEMENTY GRAFICZNE: `StringInfo."
                 "LengthInTextElements` albo `GetTextElementEnumerator`. Samo liczenie runów "
                 "(`Rune`) NIE wystarcza — run to skalar Unicode, a jeden GRAPHEME (np. emoji "
                 "z modyfikatorem tonu skóry) składa się z kilku runów."
             ),
             expect="""Length liczy jednostki UTF-16; emoji to surogaty. Licz graphemy przez StringInfo.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: surrogat, parę zastępczą, pare zastepcza, poza bmp.""")
]


def fill() -> None:
    register(_T)
