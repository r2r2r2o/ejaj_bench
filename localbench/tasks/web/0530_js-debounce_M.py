# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=js-debounce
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""js-debounce — JS: debounce (realny test)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import js_eval

_DEBOUNCE_CLOCK = r'''
// Zaufany wirtualny zegar: deterministyczne kroki, bez zależności od schedulera.
let now=0, nextId=1;
const timers=new Map();
globalThis.setTimeout=(fn,delay)=>{const id=nextId++; timers.set(id,{fn,when:now+Number(delay)}); return id;};
globalThis.clearTimeout=(id)=>timers.delete(id);
function advance(ms) {
  const end=now+ms;
  while (true) {
    const due=[...timers.entries()].filter(([,v])=>v.when<=end).sort((a,b)=>a[1].when-b[1].when||a[0]-b[0])[0];
    if (!due) break;
    now=due[1].when; timers.delete(due[0]); due[1].fn();
  }
  now=end;
}
'''

_T: list[Task] = [
    Task(key="js-debounce", domain="javascript", level=3, lang="pl", title="JS: debounce (realny test)",
         prompt=("Napisz funkcję `debounce(fn, ms)` — wywołuje `fn` dopiero po `ms` ms ciszy od ostatniego wywołania. "
                 "Eksportuj przez `export function debounce`.\nZwróć kod w ```js."),
         max_tokens=550,
         evaluator=js_eval(r"setTimeout|clearTimeout", """
const calls=[];
const d=debounce((...args)=>calls.push({at:now,args}),50);
d('first'); advance(40); d('last',7); advance(10);
if (calls.length!==0) throw new Error('wywolano przed cisza po ostatnim wywolaniu');
advance(39);
if (calls.length!==0) throw new Error('zbyt wczesne wywolanie');
advance(1);
if (calls.length!==1 || calls[0].at!==90 || JSON.stringify(calls[0].args)!=='["last",7]') throw new Error('zly czas lub argumenty');
d('again'); advance(50);
if (calls.length!==2 || calls[1].at!==140 || calls[1].args[0]!=='again') throw new Error('kolejna seria');
console.log('PASS');
""", export_names=('debounce',), prelude_js=_DEBOUNCE_CLOCK),
         expect="```js\nexport function debounce(fn, ms) {\n  let timer = null;\n  return (...args) => {\n    if (timer) clearTimeout(timer);\n    timer = setTimeout(() => fn(...args), ms);\n  };\n}\n```")
]


def fill() -> None:
    if not _T[0].solution:
        _T[0].solution = 'export function debounce(fn, ms) {\n  let timer = null;\n  return (...args) => {\n    if (timer) clearTimeout(timer);\n    timer = setTimeout(() => fn(...args), ms);\n  };\n}\n'
    register(_T)
