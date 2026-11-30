# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wiedza-v-biologia-skala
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
"""wiedza-v-biologia-skala — Wiedza: skala wielkości w biologii (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wiedza-v-biologia-skala", domain="wiedza", level=5, tags=["statyczna"],
             title="Wiedza: skala wielkości w biologii (very hard)",
             prompt=(
                 'Uporządkuj od najmniejszego: komórka bakteryjna, wirus, komórka ludzka, cząsteczka DNA, mitochondrium. Podaj przybliżony rząd wielkości każdego z nich.'
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['nanometr', 'nm'],
                 ['mikrometr', 'µm'],
                 ['wirus', '20', '100 nm'],
                 ['bakteri', '1', '2 µm'],
                 ['dna', '2 nm', 'średnic'],
             ]),
             solution=(
                 "Od najmniejszego: cząsteczka DNA (średnica ok. 2 NANOMETRÓW — to pojedyncza "
                 "helisa), WIRUS (20–300 NM), mitochondrium (ok. 0,5–1 MIKROMETRA), komórka "
                 "BAKTERII (1–2 MIKROMETRY), komórka LUDZKA (10–100 µm). Kluczowa pomyłka: "
                 "wirus jest MNIEJSZY od bakterii, ale większy od cząsteczki DNA."
             ),
             expect="DNA 2 nm < wirus 20–300 nm < mitochondrium < bakteria 1–2 µm < komórka ludzka.")
]


def fill() -> None:
    register(_T)
