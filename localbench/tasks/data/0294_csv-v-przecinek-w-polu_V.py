# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=csv-v-przecinek-w-polu
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""csv-v-przecinek-w-polu — CSV: przecinek w polu i rozjazd kolumn (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="csv-v-przecinek-w-polu", domain="csv", level=5, tags=["statyczna"],
             title="CSV: przecinek w polu i rozjazd kolumn (very hard)",
             prompt=(
                 "Plik ma nagłówek `id,nazwa,opis` (3 kolumny). Wiersz danych wygląda tak:\n"
                 "`7,Ala,miła,spokojna`\n"
                 "Wyjaśnij, dlaczego parser widzi cztery pola mimo trzech kolumn w nagłówku. "
                 "Podaj, jak powinien wyglądać poprawny zapis."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["4 kolumn", "cztery kolumn", "4 pól", "cztery pola"],
                 ["rozdziel", "separator", "przecinek jest separatorem", "dzieli"],
                 ["w cudzysłow", "w cudzyslow", "zacytow", "ujm"],
                 ['"miła,spokojna"', "mil,spokojna", "w cudzysłowie", "w cudzyslowie"],
                 ["nie jest błęd", "parser ma rację", "poprawnie", "to nie błąd parsera"],
             ]),
             solution=(
                 'Parser widzi 4 pola: przecinek jest separatorem, więc '
                 '`miła,spokojna` rozpada się na dwa pola i wiersz ma 4 kolumny przy '
                 'nagłówku 3-kolumnowym. To NIE błąd parsera — plik jest źle zapisany. '
                 'Poprawnie — pole w cudzysłowach: `7,Ala,"miła,spokojna"`.'
             ),
             expect="""4 pola zamiast 3 — przecinek w niecytowanym polu; poprawnie w cudzysłowach.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: rozdziel, separator, przecinek jest separatorem, dzieli, "miła,spokojna", mil,spokojna, w cudzysłowie, w cudzyslowie.""")
]


def fill() -> None:
    register(_T)
