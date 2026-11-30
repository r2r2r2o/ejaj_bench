# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-u-skladnia-zlozona
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""pl-u-skladnia-zlozona — Polski: rodzaje zdań złożonych (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-u-skladnia-zlozona", domain="polski", level=6, tags=["statyczna"],
             title="Polski: rodzaje zdań złożonych (ultra hard)",
             prompt=(
                 "Rozbierz zdanie: „Powiedział, że przyjdzie, gdy skończy pracę, ale nie wiedział, "
                 "czy zdąży”. Wskaż typy zdań podrzędnych i relacje."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["dopełnieniow", "dopelnieniow", "dopełnieniowe", "dopelnieniowe"],
                 ["okolicznikow", "okolicznikowe", "czasow", "czasowe"],
                 ["współrzędn", "wspolrzedn", "współrzędnie", "wspolrzednie"],
                 ["przeciwstawien", "przeciwstawn", "ale", "kontrast"],
                 ["podrzędn", "podrzedn", "nadrzędn", "nadrzedn"],
                 ["zdanie złożone", "wielokrotnie złożone", "wielokrotnie zlozone"],
             ]),
             solution=(
                 "To zdanie WIELOKROTNIE ZŁOŻONE. „że przyjdzie” to zdanie DOPEŁNIENIOWE (odpowiada "
                 "na „co powiedział?”). „gdy skończy pracę” to OKOLICZNIKOWE CZASOWE (odpowiada "
                 "na „kiedy?”). „ale nie wiedział…” łączy się WSPÓŁRZĘDNIE PRZECIWSTAWNIE z "
                 "poprzedzającym (kontrast przez `ale`). „czy zdąży” to kolejne DOPEŁNIENIOWE "
                 "(od „nie wiedział”). Relacja: dwa zdania PODRZĘDNE wiszą przy swoich "
                 "NADRZĘDNYCH, a całość spina spójnik współrzędny."
             ),
             expect="Dopełnieniowe + okolicznikowe czasowe + współrzędne przeciwstawne; wielokrotnie złożone.")
]


def fill() -> None:
    register(_T)
