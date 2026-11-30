# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=js-flatten
# verifier_kind=consistency
# execution_requirement=always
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
"""js-flatten — JS: własna rekurencja — flatten

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import js_eval

_T: list[Task] = [
    Task(key="js-flatten", domain="javascript", level=3, lang="pl", title="JS: własna rekurencja — flatten",
         prompt=("Napisz funkcję `flatten(arr, depth)` spłaszczającą zagnieżdżone tablice do podanego poziomu "
                 "(domyślnie 1). Eksportuj przez `export function flatten`.\nZwróć kod w ```js."),
         max_tokens=550,
         evaluator=js_eval(r"isArray|flat", """
const r1 = flatten([1,[2,[3,[4]]]], 1);
if (JSON.stringify(r1) !== JSON.stringify([1,2,[3,[4]]])) throw new Error('depth1: '+JSON.stringify(r1));
const r2 = flatten([1,[2,[3,[4]]]], Infinity);
if (JSON.stringify(r2) !== JSON.stringify([1,2,3,4])) throw new Error('inf: '+JSON.stringify(r2));
const r3 = flatten([1,[2]]);
if (JSON.stringify(r3) !== JSON.stringify([1,2])) throw new Error('default: '+JSON.stringify(r3));
const r4 = flatten([1,[2,[3,[4]]]], 2);
if (JSON.stringify(r4) !== JSON.stringify([1,2,3,[4]])) throw new Error('depth2: '+JSON.stringify(r4));
const r0 = flatten([1,[2]], 0);
if (JSON.stringify(r0) !== JSON.stringify([1,[2]])) throw new Error('depth0: '+JSON.stringify(r0));
console.log('PASS');
""", export_names=('flatten',)),
         expect="```js\nexport function flatten(arr, depth = 1) {\n  const out = [];\n  for (const el of arr) {\n    if (Array.isArray(el) && depth > 0) {\n      out.push(...flatten(el, depth - 1));\n    } else {\n      out.push(el);\n    }\n  }\n  return out;\n}\n```")
]


def fill() -> None:
    if not _T[0].solution:
        _T[0].solution = 'export function flatten(arr, depth = 1) {\n  const out = [];\n  for (const el of arr) {\n    if (Array.isArray(el) && depth > 0) {\n      out.push(...flatten(el, depth - 1));\n    } else {\n      out.push(el);\n    }\n  }\n  return out;\n}\n'
    register(_T)
