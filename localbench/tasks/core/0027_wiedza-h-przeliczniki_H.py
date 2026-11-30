# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wiedza-h-przeliczniki
# verifier_kind=consistency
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
"""wiedza-h-przeliczniki — Wiedza: jednostki i przeliczniki (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wiedza-h-przeliczniki", domain="wiedza", level=4, tags=["edge", "statyczna"],
             title="Wiedza: jednostki i przeliczniki (hard)",
             prompt=(
                 "Podaj: (a) ile watów ma 1 KM (konia mechanicznego), (b) ile bajtów ma "
                 "1 KiB (a nie 1 kB), (c) ile stopni Celsjusza to 0 K. Uzasadnij każdą liczbę."
             ),
             max_tokens=500,
             evaluator=must_have([
                 # `trafienie()` celowo NIE dopasowuje „735” do „735,498” — granica
                 # `(?![.,]\d)` chroni przed łapaniem cyfr w środku liczby. Przy
                 # przelicznikach to za ostre: poprawne odpowiedzi podają pełną
                 # precyzję (735,498 W; −273,15 °C). Warianty niżej pokrywają
                 # dokładne wartości, a nie skracają ich do 3 cyfr.
                 ["735,498", "735.498", "735,5", "735.5", "735", "736"],
                 ["1024"],
                 ["−273", "-273", "273,15", "273.15"],
                 ["nie 1000", "nie 1000", "binarn", "2^10", "210"],
             ]),
             solution=(
                 '(a) 1 KM (metryczny, konia mechanicznego) = 735,49875 W ≈ 735,5 W — '
                 'definicja z 1979 r.; końska moc brytyjska (hp) to ok. 745,7 W, więc '
                 'uważaj na jednostkę.\n'
                 '(b) 1 KiB = 1024 B = 2^10 B, a 1 kB = 1000 B — przedrostki binarne '
                 '(Ki, Mi, Gi) są potęgami dwójki, dziesiętne (k, M, G) potęgami '
                 'dziesiątki; producenci dysków używają dziesiętnych, systemy — binarnych.\n'
                 '(c) 0 K = −273,15 °C — zero absolutne, dolna granica temperatury.'
             ),
             expect="735,5 W; 1024 B (2^10); −273,15 stopni Celsjusza")
]


def fill() -> None:
    register(_T)
