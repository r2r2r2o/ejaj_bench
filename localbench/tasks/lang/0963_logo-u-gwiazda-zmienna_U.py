# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logo-u-gwiazda-zmienna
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""logo-u-gwiazda-zmienna — Logo: gwiazda z licznikiem i zmienną długości

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="logo-u-gwiazda-zmienna", domain="logo", level=6,
             title="Logo: gwiazda z licznikiem i zmienną długości",
             prompt=(
                 "Napisz program, który rysuje 5 kolejnych boków gwiazdy pięcioramiennej "
                 "(skręt 144°) o rosnących długościach. Użyj zmiennej i policz, ile odcinków "
                 "powstanie. Wyjaśnij w komentarzu, czy żółw wróci dokładnie do punktu "
                 "startu i dlaczego."
             ),
             max_tokens=1350,
             # F0455: przy STAŁYM skręcie 144° i rosnących bokach powrót do startu
             # jest niemożliwy (domknięcie pentagramu wymaga równych boków) —
             # stara grupa premiowała obietnicę „wraca do punktu startu”.
             # Obietnica powrotu to błędna teza (strażnik chroni „NIE wróci”).
             evaluator=reject_specific_claim(must_have([
                 ["repeat 5", "5 ["],
                 ["make", "set"],
                 ["rt 144", "right 144", "144"],
                 ["fd :", "forward :", "fd :d"],
                 ["5", "pięć"],
                 ["nie wróci", "nie wraca", "nie domyka", "nie domknie",
                  "nie zamyka", "niemożliw", "rzut", "wypadkowa", "nierówne",
                  "nierowne", "różne długości", "rozne dlugosci"],
             ]), [r"wraca do punktu startu", r"wroci do punktu startu",
                   r"wraca do startu", r"wroci do startu",
                   r"figura domknieta", r"gwiazda domknieta", r"domyka sie",
                   r"punkt startu osiagalny", r"zamknieta",
                   r"wraca dokladnie do punktu startu"]),
             solution=(
                 "make \"d 50\n"
                 "repeat 5 [\n"
                 "  fd :d\n"
                 "  rt 144\n"
                 "  make \"d :d + 10\n"
                 "]\n\n"
                 "; Powstanie 5 odcinków (repeat 5). Żółw NIE WRÓCI do punktu startu:\n"
                 "; przy stałym skręcie 144° domknięcie wymaga równych boków (symetria\n"
                 "; pentagramu), a rosnące długości dają niezerową wypadkową — rzut sumy\n"
                 "; wektorów na kierunek pierwszego boku nie znika. Odpowiedź: 5 odcinków."
             ),
             expect="""repeat 5, rt 144, zmienna :d; 5 odcinków.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: make, set, fd :, forward :, fd :d, nie wróci, nie wraca, nie domyka, nie domknie, nie zamyka, niemożliw, rzut, wypadkowa, nierówne, nierowne, różne długości, rozne dlugosci.""")
]


def fill() -> None:
    register(_T)
