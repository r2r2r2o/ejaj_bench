"""js-array-metody — JS: map/filter/reduce — grupowanie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import js_eval

_T: list[Task] = [
    Task(key="js-array-metody", domain="javascript", difficulty=2, lang="pl", title="JS: map/filter/reduce — grupowanie",
         prompt=("Napisz funkcję `groupBy(arr, key)` zwracającą obiekt: {wartość_klucza: [elementy]}. "
                 "Użyj `reduce`. Eksportuj przez `export function groupBy`.\nZwróć kod w ```js."),
         max_tokens=500,
         evaluator=js_eval(r"reduce", """
const data = [{t:'a',v:1},{t:'b',v:2},{t:'a',v:3}];
const g = groupBy(data, 't');
if (!globalThis.__lb_group_reduce_calls.has(data)) throw new Error('groupBy nie używa reduce na tablicy wejściowej');
if (!Array.isArray(g.a) || !Array.isArray(g.b) || g.a.length !== 2 || g.b.length !== 1 ||
    g.a[0] !== data[0] || g.a[1] !== data[2] || g.b[0] !== data[1] ||
    Reflect.ownKeys(g).length !== 2) throw new Error('zle elementy lub dodatkowe grupy');
if (Reflect.ownKeys(groupBy([], 't')).length !== 0) throw new Error('pusta tablica ma puste grupy');
const h = groupBy(data, 'v');
if (!Array.isArray(h['1']) || h['1'][0] !== data[0] || h['2'][0] !== data[1] || h['3'][0] !== data[2]) throw new Error('zly klucz');
const tricky=[{t:'__proto__'},{t:'constructor'},{t:'toString'}];
const j=groupBy(tricky,'t');
for (const x of tricky) if (!Object.hasOwn(j,x.t) || j[x.t].length!==1 || j[x.t][0]!==x) throw new Error('klucz prototypowy');
console.log('PASS');
""", export_names=('groupBy',), prelude_js="""
const __lb_original_reduce = Array.prototype.reduce;
globalThis.__lb_group_reduce_calls = new WeakSet();
Array.prototype.reduce = function(...args) {
  globalThis.__lb_group_reduce_calls.add(this);
  return Reflect.apply(__lb_original_reduce, this, args);
};
"""),
         expect="arr.reduce((acc, el) => { (acc[el[key]] ??= []).push(el); return acc; }, Object.create(null))")
]


def fill() -> None:
    if not _T[0].solution:
        _T[0].solution = 'export function groupBy(arr, key) {\n  return arr.reduce((acc, el) => {\n    const k = el[key];\n    (acc[k] ??= []).push(el);\n    return acc;\n  }, Object.create(null));\n}\n'
    register(_T)
