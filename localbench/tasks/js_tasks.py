"""JavaScript (node): kod uruchamiany realnie + edge case'y języka."""
from __future__ import annotations

import re

from . import Task, register
from ._ext import js_eval, kw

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

_T: list[Task] = []


def fill() -> None:
    attach_solutions()
    register(_T)


_T += [
    Task(key="js-closure", domain="javascript", difficulty=3, lang="pl", title="JS: domknięcie w pętli (edge)",
         prompt=("Co wypisze poniższy kod i dlaczego? Podaj poprawioną wersję z `let`. Zwróć krótkie wyjaśnienie "
                 "oraz kod w ```js.\n\n```js\nfor (var i = 0; i < 3; i++) {\n  setTimeout(() => console.log(i), 0);\n}\n```"),
         max_tokens=500,
         evaluator=lambda text, _r=(""): _closure(text),
         expect="Wypisze 3, 3, 3 — `var` ma zasięg funkcyjny, wszystkie domknięcia widzą tę samą zmienną po pętli. "
                "Z `let` każda iteracja ma własne wiązanie: 0, 1, 2."),
    Task(key="js-this", domain="javascript", difficulty=3, lang="pl", title="JS: `this` i metody",
         prompt=("Dlaczego `const f = obj.metoda; f()` rzuca błąd lub daje `undefined`? Podaj dwa sposoby "
                 "zachowania kontekstu (`bind`, arrow). Kod w ```js."),
         max_tokens=600,
         evaluator=lambda text, _r=(""): _this(text),
         expect="`this` wiąże się przy wywołaniu, nie przy przypisaniu: `f()` traci `obj`. Naprawa: `obj.metoda.bind(obj)` "
                "albo arrow function przechwytująca `this` z otoczenia."),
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
         expect="arr.reduce((acc, el) => { (acc[el[key]] ??= []).push(el); return acc; }, Object.create(null))"),
    Task(key="js-async-await", domain="javascript", difficulty=2, lang="pl", title="JS: async i kolejność",
         prompt=("W jakiej kolejności wypiszą się logi A, B, C, D? Uzasadnij jednym zdaniem (mikrotaski vs makrotaski).\n\n"
                 "```js\nconsole.log('A');\nsetTimeout(() => console.log('D'), 0);\nPromise.resolve().then(() => console.log('C'));\n"
                 "console.log('B');\n```"),
         max_tokens=350,
         evaluator=kw([("kolejność", ["a, b, c, d", "a b c d", "abcd"]),
                       ("uzasadnienie", ["mikrotask", "mikrozadan", "promise", "kolejk", "settimeout", "makrotask"])]),
         expect="A, B, C, D — synchroniczne A/B, potem mikrotaski (Promise .then → C), na końcu makrotaski (setTimeout → D)."),
    Task(key="js-nullish", domain="javascript", difficulty=2, lang="pl", title="JS: ?? vs ||",
         prompt=("Czym różni się `a ?? b` od `a || b`? Podaj przykład, gdy wynik jest różny, i wyjaśnij jedną linią."),
         max_tokens=350,
         evaluator=kw([("?? tylko null/undefined", ["null", "undefined", "nullish"]),
                       ("|| falsy", ["falsy", "pusty string", "false", "nan"]),
                       ("0 vs ??", ["0 ??", "0 ||", "zwraca 0", "0 zamiast", "traktuje 0", "0 jako"]),
                       ("przykład", ["0 ?? 5", "0 || 5", "zamiast", "przykład", "np."])]),
         expect="`??` zwraca prawą stronę tylko gdy lewa to null/undefined. `||` także dla 0, '', false, NaN — "
                "więc `0 ?? 5` da 0, a `0 || 5` da 5."),
    Task(key="js-json-clone", domain="javascript", difficulty=3, lang="pl", title="JS: kopiowanie obiektów (edge)",
         prompt=("Dlaczego `JSON.parse(JSON.stringify(obj))` nie jest poprawnym deep clone? Wymień 3 rzeczy, "
                 "które gubi lub psuje, i podaj lepsze rozwiązanie (`structuredClone`)."),
         max_tokens=800,
         evaluator=kw([("gubi typy", ["date", "dat", "dated", "regexp", "map", "set", "bigint", "funkcj", "function", "undefined"]),
                       ("cykle", ["cykl", "robot", "rekuren", "circular", "self"]),
                       ("structuredClone", ["structuredclone"]),
                       ("referencje", ["referenc", "współdziel", "wspoldziel", "kopia", "odtworz", "głębok", "glebok", "deep",
                                       "nie zachowuje", "gubi", "nie kopiuje"])]),
         expect="Gubi `undefined`, funkcje, `Date` (staje się stringiem), `Map`/`Set`, `BigInt` (rzuca), nie radzi "
                "sobie z cyklami. Poprawnie: `structuredClone(obj)` (obsługuje cykle i większość typów wbudowanych)."),
    Task(key="js-promise-all", domain="javascript", difficulty=2, lang="pl", title="JS: Promise.all vs allSettled",
         prompt=("Czym różni się `Promise.all` od `Promise.allSettled`? Co się dzieje, gdy jedna obietnica "
                 "zostanie odrzucona? Maksymalnie 3 zdania."),
         max_tokens=350,
         evaluator=kw([("all przerywa", ["odrzuc", "reject", "błąd", "blad", "przeryw", "fail"]),
                       ("allSettled zbiera", ["wszystk", "status", "fulfilled", "rejected", "settled"]),
                       ("użycie", ["wszystkie", "niezależn", "niezalezn", "część", "czesc"])]),
         expect="`Promise.all` odrzuca natychmiast przy pierwszym błędzie (pozostałe wyniki przepadają). "
                "`Promise.allSettled` czeka na wszystkie i zwraca status każdej. AllSettled używaj, gdy częściowe "
                "sukcesy są OK."),
    Task(key="js-flatten", domain="javascript", difficulty=3, lang="pl", title="JS: własna rekurencja — flatten",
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
         expect="arr.flat(depth) lub rekurencyjna implementacja z Array.isArray"),
    Task(key="js-protypy", domain="javascript", difficulty=3, lang="pl", title="JS: prototypy i class",
         prompt=("Dlaczego dodawanie metody do `Array.prototype` jest ryzykowne? Podaj dwa konkretne problemy "
                 "(`for...in`, kolizje z natywnymi). Maksymalnie 3 zdania."),
         max_tokens=400,
         evaluator=kw([("for in", ["for...in", "for in", "enumerab", "wyliczal"]),
                       ("kolizja", ["kolizj", "nadpis", "konflikt", "przyszł", "przyszl", "spec"]),
                       ("globalny", ["globaln", "wszystk", "każd", "kazd", "wszystkich tablic"])]),
         expect="Metoda staje się wyliczalna w `for...in` po wszystkich tablicach (psuje cudzy kod). Może nadpisać "
                "istniejącą/natwną metodę lub wejść w kolizję z przyszłą wersją języka. Działa globalnie na każdą tablicę."),
    Task(key="js-moduly", domain="javascript", difficulty=2, lang="pl", title="JS: import/export",
         prompt=("Czym różni się `export default` od `export const`? Podaj po jednym przykładzie importu "
                 "i wyjaśnij, dlaczego default utrudnia refaktor (nazwa dowolna)."),
         max_tokens=1000,
         evaluator=kw([("default", ["export default", "domyśln"]),
                       ("named", ["named", "eksport nazwany", "nazwany eksport", "{ foo }", "export const"]),
                       ("import", ["import"]), ("refaktor", ["refaktor", "dowolną nazw", "dowolna nazw", "inna nazw"])]),
         expect="`export default` eksportuje jedną wartość importowaną pod dowolną nazwą (`import X from './m'`); "
                "`export const foo` to eksport nazwany (`import { foo }`). Default utrudnia wyszukiwanie i refaktor, "
                "bo nazwa w importach nie musi odpowiadać definicji."),
    Task(key="js-pulapka-parseint", domain="javascript", difficulty=2, lang="pl", tags=["edge"],
         title="Edge case: parseInt i sort",
         prompt=("Dlaczego `[10, 9, 1].sort()` daje `[1, 10, 9]`? Podaj poprawne sortowanie liczb i wytłumacz "
                 "`parseInt('08')` vs `parseInt('08', 10)` w jednym zdaniu.\nKod w ```js."),
         max_tokens=550,
         evaluator=kw([("string sort", ["string", "leksykograf", "tekstow", "alfabetycz", "porównuj", "porownuj"]),
                       ("comparator", ["(a, b) => a - b", "a - b", "a-b", "comparator", "compar"]),
                       ("parseInt radix", ["radix", "podstaw", "10", "ósemk", "osemk", "dziesi"])]),
         expect="`sort()` bez komparatora porównuje stringi (leksykograficznie), więc '10' < '9'. Poprawnie: "
                "`sort((a,b) => a - b)`. `parseInt('08')` bez radixu w nowoczesnym JS daje 8 (ES5+ wymusza 10), "
                "ale zawsze warto podawać radix: `parseInt('08', 10)`."),
    Task(key="js-debounce", domain="javascript", difficulty=3, lang="pl", title="JS: debounce (realny test)",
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
         expect="let t; return (...a) => { clearTimeout(t); t = setTimeout(() => fn(...a), ms); }"),
]


# ---------------------------------------------------------------- rozwiązania wzorcowe
SOLUTIONS = {
    "js-array-metody": """export function groupBy(arr, key) {
  return arr.reduce((acc, el) => {
    const k = el[key];
    (acc[k] ??= []).push(el);
    return acc;
  }, Object.create(null));
}
""",
    "js-flatten": """export function flatten(arr, depth = 1) {
  const out = [];
  for (const el of arr) {
    if (Array.isArray(el) && depth > 0) {
      out.push(...flatten(el, depth - 1));
    } else {
      out.push(el);
    }
  }
  return out;
}
""",
    "js-debounce": """export function debounce(fn, ms) {
  let timer = null;
  return (...args) => {
    if (timer) clearTimeout(timer);
    timer = setTimeout(() => fn(...args), ms);
  };
}
""",
}


def attach_solutions() -> None:
    for task in _T:
        if not task.solution and task.key in SOLUTIONS:
            task.solution = SOLUTIONS[task.key]


def _closure(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").lower()
    checks = {
        "wynik 3,3,3": bool(_re.search(r"3[,\s]+3[,\s]+3", body)) or "3 3 3" in body,
        "var zasieg funkcyjny": "var" in body and any(k in body for k in ("funkcyjn", "hoist", "wspóln", "wspoln", "jedn")),
        "let poprawka": "let" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _this(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        "this przy wywołaniu": any(k in body for k in ("przy wywołaniu", "utrata kontekstu", "traci kontekst", "nie ma this", "undefined")),
        "bind": "bind" in body,
        "arrow": "=>" in body or "arrow" in body or "strzałk" in body or "strzalk" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())
