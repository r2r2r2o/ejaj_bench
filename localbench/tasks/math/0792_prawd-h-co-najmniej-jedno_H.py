# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prawd-h-co-najmniej-jedno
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
"""prawd-h-co-najmniej-jedno — Prawdopodobieństwo: „co najmniej jedna szóstka” w trzech rzutach (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prawd-h-co-najmniej-jedno", domain="prawdopodobienstwo",
             level=4, tags=["edge"],
             title="Prawdopodobieństwo: „co najmniej jedna szóstka” w trzech rzutach (H)",
             prompt=(
                 "Rzucamy kostką trzy razy. Student liczy prawdopodobieństwo, że wypadnie co "
                 "najmniej jedna szóstka, jako 1/6 + 1/6 + 1/6 = 1/2. Wyjaśnij błąd i podaj "
                 "poprawną wartość."
             ),
             max_tokens=850,
             evaluator=must_have([
                 ["91/216", "91/216", "0,421", "0.421", "42,1", "42.1"],
                 ["dodaj", "dodać", "dodac", "sumowan", "suma"],
                 ["żadn", "zadn", "ani jednej", "ani jednej"],
                 ["niezależn", "niezalezn", "iloczyn", "mnoż", "mnoz"],
                 ["zdarzenia rozłączn", "rozlaczn", "rozłączn", "wykluczaj", "nakład", "naklad"],
             ]),
             solution=(
                 "Błąd to DODAWANIE prawdopodobieństw zdarzeń, które nie są ROZŁĄCZNE: „szóstka "
                 "w pierwszym rzucie” i „szóstka w drugim” mogą wystąpić naraz, więc ich "
                 "prawdopodobieństwa się NAKŁADAJĄ i prosta SUMA liczy wspólne przypadki "
                 "wielokrotnie. Poprawna droga to zdarzenie przeciwne: policzyć, że w żadnym z "
                 "trzech rzutów nie ma szóstki — prawdopodobieństwo wynosi (5/6)³ = 125/216, bo "
                 "rzuty są NIEZALEŻNE i prawdopodobieństwa się MNOŻĄ. Wynik: 1 − 125/216 = "
                 "91/216 ≈ 0,421, czyli 42,1%, a nie 50%. Wzór ogólny: P(co najmniej jedno) = "
                 "1 − P(ani jednego) — jest to jedyna wygodna droga przy „co najmniej”, bo "
                 "warianty (dokładnie jedna, dwie, trzy) trzeba by zliczać osobno. Droga "
                 "wprost: dokładnie jedna to 3 · (1/6)(5/6)² = 75/216, dokładnie dwie to "
                 "3 · (1/6)²(5/6) = 15/216, trzy to 1/216; razem 75 + 15 + 1 = 91/216. Zasada: "
                 "przy „co najmniej jedno” zawsze licz dopełnienie, a sumować wolno tylko "
                 "zdarzenia rozłączne."
             ),
             expect="""1 − (5/6)³ = 91/216 ≈ 0,421; dodawanie 1/6 trzykrotnie liczy część wspólną podwójnie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: dodaj, dodać, dodac, sumowan, suma, żadn, zadn, ani jednej, ani jednej, niezależn, niezalezn, iloczyn, mnoż, mnoz, zdarzenia rozłączn, rozlaczn, rozłączn, wykluczaj, nakład, naklad.""")
]


def fill() -> None:
    register(_T)
