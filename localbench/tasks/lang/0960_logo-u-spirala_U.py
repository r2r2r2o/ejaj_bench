# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logo-u-spirala
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""logo-u-spirala — Logo: spirala i suma (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="logo-u-spirala", domain="logo", level=6,
             title="Logo: spirala i suma (ultra hard)",
             prompt=(
                 "Program: `make \"d 10  repeat 10 [forward :d right 30 make \"d :d + 10]`\n"
                 "a) Ile boków powstanie i jakie długości?\n"
                 "b) Ile wynosi suma długości wszystkich boków?\n"
                 "c) Ile wynosi łączny obrót i czy figura się zamknie?\n"
                 "d) Dlaczego to nie jest wielokąt foremny?"
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["10", "dziesięć", "dziesiec"],
                 ["10 do 100", "10, 20, 30", "10 20 30", "100"],
                 ["550", "5 5 0", "suma"],
                 ["300", "nie zamknie", "nie zamyka"],
                 ["nie jest foremn", "różne długości", "rozne dlugosci", "spiral"],
                 ["30 stopni", "30°", "300"],
             ]),
             solution=(
                 'a) 10 boków o długościach 10, 20, 30, …, 100.\n'
                 'b) Suma = 10 + 20 + … + 100 = 10 · (1 + 2 + … + 10) = 10 · 55 = 550.\n'
                 'c) Łączny obrót = 10 × 30° = 300°, czyli MNIEJ niż pełny obrót — '
                 'figura się nie zamknie (powstanie spirala).\n'
                 'd) Wielokąt foremny ma wszystkie boki równe i wszystkie kąty równe; '
                 'tu kąty są równe (30°), ale boki rosną — to spirala, nie wielokąt foremny.'
             ),
             expect="""10 boków 10..100; suma 550; obrót 300° → nie zamyka się; boki różne.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: 10 do 100, 10, 20, 30, 10 20 30, 100, nie jest foremn, różne długości, rozne dlugosci, spiral.""")
]


def fill() -> None:
    register(_T)
