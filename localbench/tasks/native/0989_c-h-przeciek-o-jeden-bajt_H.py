# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=c-h-przeciek-o-jeden-bajt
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
"""c-h-przeciek-o-jeden-bajt — C: rozmiar policzony o jeden bajt za mało (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="c-h-przeciek-o-jeden-bajt", domain="c", level=4,
             tags=["edge"],
             title="C: rozmiar policzony o jeden bajt za mało (H)",
             prompt=(
                 "Kod robi `malloc(n * sizeof(int))`, potem kopiuje `n` elementów i dokłada jeden "
                 "terminator. Program działa poprawnie przez miesiące. Wyjaśnij, gdzie jest błąd, "
                 "jaki dokładnie mechanizm go ukrywa i co się w końcu stanie."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["poza", "za bufor", "przekroczen", "wyjści", "wyjsci", "o jeden"],
                 ["terminator", "null", "zerowy", "sentinel", "dodatkowy"],
                 ["niezdefiniowan", "nieokreślon", "undefined", "ub w c"],
                 ["przydział", "przydzial", "alloc", "alokator", "fragmentacj", "wyrównan", "wyrownan",
                  "padding", "metadan"],
                 ["nadpis", "zepsuc", "uszkodz", "psuje", "zniszcz", "korup"],
             ]),
             solution=(
                 "Błąd: bufor ma miejsce na `n` elementów, a kod zapisuje `n+1` (PRECYZYJNIE "
                 "TERMINATOR). Zapis wychodzi POZA bufor — to ZACHOWANIE NIEZDEFINIOWANE, więc "
                 "kompilator nie musi nic zgłosić. Skąd pozorną poprawność: ALKOKATOR przydziela "
                 "bloki z zaokrągleniem WYRÓWNANIA (padding) i trzyma METADANE obok danych, więc "
                 "jeden bajt za buforem często trafia w nieużywane miejsce i nic się nie dzieje. "
                 "ALE nadpisanie tej przestrzeni NISZCZY metadane sąsiedniego bloku albo cudze "
                 "dane — skutek widać dopiero przy `free()` lub w całkiem innej części programu "
                 "(KORUPCJA odroczona). Rozwiązanie: przydzielać `n + 1` elementów, liczyć rozmiar "
                 "ze `sizeof(*ptr)` i pilnować mnożenia (przepełnienie `int` przy dużym `n`)."
             ),
             expect="""Zapis n+1 elementów (terminator) poza bufor; padding/metadane alokatora ukrywają błąd; nadpisanie niszczy metadane → korupcja ujawniona później.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: niezdefiniowan, nieokreślon, undefined, ub w c.""")
]


def fill() -> None:
    register(_T)
