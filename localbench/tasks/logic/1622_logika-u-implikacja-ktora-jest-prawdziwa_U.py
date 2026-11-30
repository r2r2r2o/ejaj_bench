# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-u-implikacja-ktora-jest-prawdziwa
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""logika-u-implikacja-ktora-jest-prawdziwa — Logika: implikacja prawdziwa przy fałszywym poprzedniku (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="logika-u-implikacja-ktora-jest-prawdziwa", domain="logika", level=6,
             tags=["edge"],
             title="Logika: implikacja prawdziwa przy fałszywym poprzedniku (U)",
             prompt=(
                 "Student nie rozumie, dlaczego zdanie „Jeśli 2+2=5, to Warszawa jest stolicą "
                 "Polski” jest w logice PRAWDZIWE. Twierdzi, że to bezsens, bo przecież przesłanka "
                 "jest fałszywa. Wyjaśnij sens implikacji materialnej i wskaż, gdzie kończy się "
                 "logika, a zaczyna język potoczny."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 # treść zadania zawiera „implikacja", „prawdziwe" i „fałszywa" — punkt
                 # musi wymagać DEFINICJI (kiedy fałszywa) i nazwy reguły
                 ["implikacja materialn", "implikacji materialn", "materialn implikacj"],
                 ["tylko w jednym", "gdy poprzednik jest prawdziwy", "fałszywa tylko", "falszywa tylko",
                  "poprzednik prawdziw"],
                 ["tabelka", "tabelce", "tabel", "wartość logiczn", "wartosc logiczn"],
                 ["ex falso", "z fałszu", "z falszu", "kontrapozycj", "przeciwstawn", "przeciwstawian"],
                 ["związek treściow", "zwiazek tresciow", "przyczynow", "warunek realn", "język potoczn",
                  "jezyk potoczn", "potocznym"],
             ]),
             solution=(
                 "Implikacja MATERIALNA (`p → q`) jest fałszywa tylko w jednym przypadku: gdy "
                 "POPRZEDNIK jest prawdziwy, a następnik fałszywy. Gdy POPRZEDNIK jest FAŁSZYWY, "
                 "implikacja jest PRAWDZIWA niezależnie od następnika — i to nie jest sztuczka, "
                 "tylko definicja czytana jako obietnica: „jeżeli p, to q” nie zostaje złamana, "
                 "jeśli p nigdy nie zachodzi. Stąd TABELKA wartości logicznych i pojęcie "
                 "implikacji puste prawdziwej. Zdanie jest więc prawdziwe, bo poprzednik jest "
                 "fałszywy. Kontrast z językiem POTOCZNYM: „jeśli…, to…” sugeruje ZWIĄZEK "
                 "TREŚCIOWY albo PRZYCZYNOWY („bo”, „ponieważ”), a logika formalna tego nie "
                 "koduje — bierze tylko wartości logiczne. Rozróżnienie ma skutki praktyczne: "
                 "z fałszywej przesłanki wynika wszystko (ex falso), więc dowód oparty na błędnym "
                 "założeniu nie mówi nic o rzeczywistości; równoważnie prawdziwa jest "
                 "KONTRAPOZYCJA (¬q → ¬p), a nie odwrotność implikacji."
             ),
             expect="""Implikacja materialna fałszywa tylko przy prawdziwym poprzedniku i fałszywym następniku; fałszywy poprzednik daje prawdę; język potoczny niesie związek treściowy, logika — nie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: tabelka, tabelce, tabel, wartość logiczn, wartosc logiczn, ex falso, z fałszu, z falszu, kontrapozycj, przeciwstawn, przeciwstawian.""")
]


def fill() -> None:
    register(_T)
