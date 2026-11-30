# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=c-v-ub-znika-przy-optymalizacji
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""c-v-ub-znika-przy-optymalizacji — C: działa z -O0, psuje się z -O2 (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="c-v-ub-znika-przy-optymalizacji", domain="c", level=5,
             tags=["edge"],
             title="C: działa z -O0, psuje się z -O2 (V)",
             prompt=(
                 "Funkcja zmienia zmienną przez wskaźnik rzutowany na inny typ, a wynik odczytuje "
                 "przez zmienną lokalną. Z `-O0` działa, z `-O2` zwraca śmieci. Wyjaśnij, dlaczego "
                 "kompilator ma prawo tak zrobić, i jak napisać to poprawnie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["strict aliasing", "alias", "rygor", "aliasow"],
                 ["niezdefiniowan", "nieokreślon", "undefined", "ub w c", "ub"],
                 ["rejestr", "rejestrz", "przechowuje", "zmiennej lokaln", "założy", "zalozy", "optymaliz"],
                 ["memcpy", "char *", "unsigned char", "unii", "unia", "union"],
                 ["zakaz", "zabronion", "niedozwolon", "nie wolno", "naruszen"],
             ]),
             solution=(
                 "Zapis i odczyt tego samego obiektu przez wskaźniki RÓŻNYCH typów narusza regułę "
                 "STRICT ALIASING — w C to ZACHOWANIE NIEZDEFINIOWANE. Kompilator ma prawo ZAŁOŻYĆ, "
                 "że wskaźniki różnych typów nie wskazują tego samego obiektu, więc trzyma wartość "
                 "w REJESTRZE i nie przeładowuje jej po zapisie przez `int*` — stąd śmieci przy "
                 "-O2, a poprawny wynik przy -O0, gdzie wszystko idzie przez pamięć. To nie błąd "
                 "kompilatora, tylko ZABRONIONA konstrukcja. Poprawnie: `memcpy` (bez naruszenia "
                 "aliasów), dostęp przez `char *`/`unsigned char *` (typom znakowym wolno aliasować "
                 "wszystko), `union` w C11 albo przez typy zgodne. `-fno-strict-aliasing` maskuje "
                 "problem, ale go nie naprawia."
             ),
             expect="Naruszenie strict aliasing = UB; kompilator trzyma wartość w rejestrze; "
                    "poprawnie przez memcpy / char* / union.")
]


def fill() -> None:
    register(_T)
