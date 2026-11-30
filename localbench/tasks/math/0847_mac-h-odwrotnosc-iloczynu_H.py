# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mac-h-odwrotnosc-iloczynu
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""mac-h-odwrotnosc-iloczynu — Macierze: odwrotność iloczynu w odwrotnej kolejności (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mac-h-odwrotnosc-iloczynu", domain="macierze",
             level=4, tags=["edge"],
             title="Macierze: odwrotność iloczynu w odwrotnej kolejności (H)",
             prompt=(
                 "Student szuka odwrotności macierzy C = A·B i liczy A⁻¹·B⁻¹. Iloczyn nie daje "
                 "macierzy jednostkowej. Kolega twierdzi, że trzeba odwrócić kolejność. "
                 "Sprawdź na macierzach 2×2 i wyjaśnij, dlaczego tak być musi."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["b⁻¹·a⁻¹", "b⁻¹a⁻¹", "b-1a-1"],
                 ["odwrócon", "odwrocon", "od końca", "od konca", "odwrotnej"],
                 ["nie są przemienne", "nie sa przemienne", "nieprzemienn"],
                 ["daje i.", "= i.", "jednostkowej", "tożsamoś", "tozsamos"],
                 ["redukuje", "cofa", "zdejmowaniu", "ubra", "skarpet"],
             ]),
             solution=(
                 "Poprawnie: (A·B)⁻¹ = B⁻¹·A⁻¹ — KOLEJNOŚĆ jest ODWROTNA. Sprawdzenie: "
                 "(A·B)(B⁻¹·A⁻¹) = A·(B·B⁻¹)·A⁻¹ = A·I·A⁻¹ = A·A⁻¹ = I. Gdybyśmy użyli A⁻¹·B⁻¹, "
                 "dostalibyśmy A⁻¹·B⁻¹·A·B, a to nie redukuje się do JEDNOSTKOWEJ, bo macierze "
                 "nie są PRZEMIENNE — nie wolno przestawić A i B⁻¹. Wystarczy kontrprzykład "
                 "2×2: A = [[1,2],[0,1]] i B = [[1,0],[3,1]]. Wtedy A⁻¹·B⁻¹ ≠ B⁻¹·A⁻¹, a "
                 "sprawdzenie iloczynu od razu pokazuje, który wariant daje I. Intuicja: "
                 "odwrotność „rozbiera” operację w odwrotnej kolejności — najpierw cofnij to, "
                 "co było zrobione ostatnie. To ta sama zasada, co przy odwracaniu funkcji "
                 "złożonej: (g ∘ f)⁻¹ = f⁻¹ ∘ g⁻¹, oraz przy zdejmowaniu ubrań — buty przed "
                 "skarpetkami. Wniosek praktyczny: przy transpozycji i odwracaniu iloczynów "
                 "zawsze sprawdzaj porządek; błąd jest niewidoczny przy macierzach "
                 "komutujących (np. diagonalnych), więc testy na takich danych go nie złapią."
             ),
             expect="""(AB)⁻¹ = B⁻¹A⁻¹; macierze nie są przemienne, więc A⁻¹B⁻¹ nie redukuje do I.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: odwrócon, odwrocon, od końca, od konca, odwrotnej, daje i., = i., jednostkowej, tożsamoś, tozsamos.""")
]


def fill() -> None:
    register(_T)
