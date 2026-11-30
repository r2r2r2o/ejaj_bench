# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-u-schema-rekurencja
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
"""json-u-schema-rekurencja — JSON Schema: rekurencja i cykle

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="json-u-schema-rekurencja", domain="json", level=6,
             title="JSON Schema: rekurencja i cykle",
             prompt=(
                 "Schemat opisuje drzewo katalogów o nieograniczonej głębokości. Opisz, jak wyrazić "
                 "taką strukturę, i jakie problemy sprawiają walidatory przy takich dokumentach."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["$ref", "$defs", "definitions"],
                 ["rekurencyjn", "self-referenc", "odwołanie do samego"],
                 ["stos", "przepełnien", "nieskończon", "głębokoś"],
                 ["kotwic", "$anchor", "$id"],
                 ["cykl", "circular"],
                 ["walidator", "walidacj"],
             ]),
             solution=(
                 "Rekurencję wyraża się przez `$ref` do definicji w `$defs`: węzeł ma pole potomne "
                 "będące tablicą odwołań do samego siebie, więc schemat jest rekurencyjny, a nie "
                 "kopiowany w głąb. Przy dużych projektach używa się `$id` i `$anchor` w miejsce "
                 "długich ścieżek. Nieograniczona głębokość to ryzyko: walidator schodzi "
                 "rekurencyjnie i może przepełnić stos, a dokument z cyklem nie da się bezpiecznie "
                 "obejść. Dlatego walidatory nakładają limit głębokości, wykrywają cykle i zwracają "
                 "błąd walidacji zamiast zapętlenia."
             ),
             expect="""$ref/$defs do samego siebie; limit głębokości i wykrywanie cykli.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: rekurencyjn, self-referenc, odwołanie do samego, kotwic, $anchor, $id, walidator, walidacj.""")
]


def fill() -> None:
    register(_T)
