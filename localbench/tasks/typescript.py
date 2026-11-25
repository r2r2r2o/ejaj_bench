"""TypeScript: typy, generics, zawężanie, async, pułapki. Ocena statyczna (+ opcjonalny `tsc`)."""
from __future__ import annotations

import re

from . import Task, cs_static, matches, register

_T: list[Task] = []


def fill() -> None:
    register(_T)


TS_ONLY = "Zwróć tylko kod TypeScript w bloku ```ts, bez wyjaśnień."


def _bez_komentarzy(src: str) -> str:
    """Kod bez komentarzy liniowych i blokowych (regeksy nie punktują komentarzy)."""
    src = re.sub(r"/\*.*?\*/", " ", src, flags=re.S)
    return re.sub(r"(?m)//.*$", " ", src)


def _ts_union_narrowing(text: str, _r: str = "") -> tuple[float, str]:
    """F0465: wyczerpywalność + wykładnik przy właściwej zmiennej w każdej gałęzi.

    Stare `Math.PI|**|pow` punktowało wyczerpujący switch z błędnym
    `Math.PI * shape.r` (brak kwadratu) na 1.0. Tu: PI oraz r² (r**2, r*r
    lub pow(r,2)) i a² — każda potęga przy swojej zmiennej.
    """
    body = _bez_komentarzy(text or "")
    if not body.strip():
        return 0.0, "brak kodu w odpowiedzi"
    kwadrat = r"(?:{v}\s*\*\*\s*2|{v}\s*\*\s*{v}|pow\s*\(\s*{v}\s*,\s*2\s*\))"
    checks = {
        "galaz circle": bool(re.search(r"case\s*['\"]circle|kind\s*===?\s*['\"]circle", body, re.I)),
        "galaz square": bool(re.search(r"case\s*['\"]square|kind\s*===?\s*['\"]square", body, re.I)),
        "never": bool(re.search(r"\bnever\b", body)),
        "Math.PI": bool(re.search(r"Math\.PI", body)),
        "r do kwadratu": bool(re.search(kwadrat.format(v=r"(?:shape\.)?r\b"), body)),
        "a do kwadratu": bool(re.search(kwadrat.format(v=r"(?:shape\.)?a\b"), body)),
        "default/switch": bool(re.search(r"default\s*:|assertNever|switch\s*\(", body, re.I)),
    }
    ok = sum(checks.values())
    score = ok / len(checks)
    # Brak kwadratu w którejkolwiek gałęzi to zły wynik, nie brak ozdobnika.
    # Tak samo brak never: bez niego switch nie jest wyczerpujący (istota zadania).
    if not checks["r do kwadratu"] or not checks["a do kwadratu"] or not checks["never"]:
        score = min(score, 0.5)
    return round(score, 2), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _ts_omit(text: str, _r: str = "") -> tuple[float, str]:
    """F0466: wymagany zestaw pól to DWA pola — Omit id+createdAt albo Pick name+email.

    Stare required_any zaliczało `Omit<User,'id'>` (createdAt zostaje w typie
    publicznym) na 1.0. Tu: struktura 0.5 + pełny zestaw pól 0.5.
    """
    body = _bez_komentarzy(text or "")
    if not body.strip():
        return 0.0, "brak kodu w odpowiedzi"
    struktura = all([
        re.search(r"type\s+UserPatch", body),
        re.search(r"Partial\s*<", body),
        re.search(r"Omit\s*<|Pick\s*<", body),
    ])
    m_omit = re.search(r"Omit\s*<\s*User\s*,([^>]+)>", body)
    m_pick = re.search(r"Pick\s*<\s*User\s*,([^>]+)>", body)
    zestaw = ((m_omit and "'id'" in m_omit.group(1).replace('"', "'")
               and "'createdAt'" in m_omit.group(1).replace('"', "'"))
              or (m_pick and "'name'" in m_pick.group(1).replace('"', "'")
                  and "'email'" in m_pick.group(1).replace('"', "'")))
    score = 0.5 * struktura + 0.5 * bool(zestaw)
    return score, f"struktura={'ok' if struktura else 'NIE'} | zestaw pól={'ok' if zestaw else 'NIE'}"


def _ts_fetch(text: str, _r: str = "") -> tuple[float, str]:
    """F0467: błąd musi nieść kod statusu — status i json() to NIE zamienniki.

    Stare required_any traktowało `res.status` i `.json()` jako alternatywy,
    więc `throw new Error('fetch failed')` + json() dawało 1.0.
    Tu: baza ze struktury, ale throw bez statusu w pobliżu tnie do 0.5.
    """
    body = _bez_komentarzy(text or "")
    if not body.strip():
        return 0.0, "brak kodu w odpowiedzi"
    skladowe = [
        bool(re.search(r"async\s+function|async\s*\(", body)),
        bool(re.search(r"Promise\s*<\s*T\s*>", body)),
        bool(re.search(r"await\s+fetch", body)),
        bool(re.search(r"\.ok\b", body)),
        bool(re.search(r"\bthrow\b", body)),
        bool(re.search(r"\.json\s*\(\s*\)", body)),
    ]
    base = sum(skladowe) / len(skladowe)
    m = re.search(r"\bthrow\b", body)
    # Status w oknie ±150 znaków od throw (template, konkatenacja, pole obiektu).
    status_ok = bool(m and re.search(r"status", body[max(0, m.start() - 150):m.start() + 150], re.I))
    score = base if (not m or status_ok) else min(base, 0.5)
    # Bez .json() funkcja nie zwraca sparsowanego JSON (istota zadania).
    if not skladowe[5]:
        score = min(score, 0.5)
    return round(score, 2), (f"baza={base:.2f} | status przy throw="
                             f"{'ok' if status_ok else 'NIE (cięcie do 0.5)' if m else 'brak throw'}")


def _ts_greet(text: str, _r: str = "") -> tuple[float, str]:
    """F0469: nazwa parametru dowolna (backreferencja), jawny `!` dyskwalifikuje.

    Stary regex oczekiwał literalnie `name`, więc poprawne `who` traciło
    punkty (0.8). Tu: opcjonalny parametr string o dowolnej nazwie + obsługa
    nulla z TĄ nazwą; `!` na parametrze (prompt zakazuje) daje 0.
    """
    body = _bez_komentarzy(text or "")
    if not body.strip():
        return 0.0, "brak kodu w odpowiedzi"
    m = re.search(r"function\s+greet\s*\(\s*(\w+)\?\s*:\s*string", body)
    nazwa = m.group(1) if m else ""
    podpis_ok = bool(m)
    obsluga_ok = bool(nazwa and re.search(
        rf"{re.escape(nazwa)}\s*\?\?|if\s*\(\s*!?{re.escape(nazwa)}\b|"
        rf"{re.escape(nazwa)}\s*===?\s*undefined|{re.escape(nazwa)}\s*\|\|", body))
    # Jawny non-null assertion na parametrze — prompt wprost zakazuje `!`.
    bang = bool(nazwa and re.search(rf"{re.escape(nazwa)}\s*!|!\s*{re.escape(nazwa)}\b\s*[).]", body))
    if bang:
        # `!nazwa` w warunku if to obsługa nulla, nie zakazany `!` — odfiltruj.
        if_only = re.sub(rf"if\s*\(\s*!{re.escape(nazwa)}\b[^)]*\)", " ", body)
        bang = bool(re.search(rf"{re.escape(nazwa)}\s*!", if_only))
    if bang:
        return 0.0, f"jawny `!` na parametrze {nazwa} (prompt zakazuje)"
    # Dobicie 2026-11-24: premia za brak `!` tylko przy pozytywnym sygnale —
    # warunek negatywny nie może dodawać (śmieć „qwerty” zbierał 0.2).
    score = 0.4 * podpis_ok + 0.4 * obsluga_ok + (0.2 if (podpis_ok or obsluga_ok) else 0.0)
    return round(score, 2), (f"podpis={'ok' if podpis_ok else 'NIE'} "
                             f"({nazwa or '?'}) | obsluga={'ok' if obsluga_ok else 'NIE'} | brak `!`=ok")


def _ts_guard(text: str, _r: str = "") -> tuple[float, str]:
    """F0470: predykat wiąże `every` z testem na stringi, nie z samą nazwą.

    Stare regeksy (sygnatura + isArray + every) zaliczały predykat testujący
    `typeof v === 'number'` na 1.0. Tu: brak testu typeof-==='string' albo
    brak Array.isArray tnie do 0.5 (deklarowany predykat kłamie / crash).
    """
    body = _bez_komentarzy(text or "")
    if not body.strip():
        return 0.0, "brak kodu w odpowiedzi"
    sygn = bool(re.search(r"x\s+is\s+string\[\]", body))
    is_arr = bool(re.search(r"Array\.isArray", body))
    every = bool(re.search(r"\bevery\s*\(", body))
    test = bool(re.search(r"typeof\s+\w+\s*===\s*['\"]string['\"]|typeof\s+\w+\s*==\s*['\"]string['\"]", body))
    base = (sygn + is_arr + every + test) / 4
    score = base if (test and is_arr) else min(base, 0.5)
    return round(score, 2), (f"sygnatura={'ok' if sygn else 'NIE'} | isArray={'ok' if is_arr else 'NIE'} | "
                             f"every={'ok' if every else 'NIE'} | test stringów={'ok' if test else 'NIE'}")

_T += [
    Task(
        key="ts-generics", domain="typescript", difficulty=2, lang="pl",
        title="Generics: funkcja grupująca",
        prompt=(
            "Napisz generyczną funkcję `groupBy`, która przyjmuje tablicę obiektów i nazwę pola, a zwraca "
            "słownik tablic zgrupowanych po wartości tego pola. Nazwa funkcji: groupBy.\n" + TS_ONLY
        ),
        max_tokens=700, kind="ts",
        evaluator=cs_static(
            required=[r"<\s*T[^>]*>", r"K\s+extends\s+keyof\s+T", r"Record<\s*string\s*,\s*T\[\]\s*>",
                      r"for\s*\(|\breduce\b"],
            required_any=[r"String\s*\(", r"\.push\s*\(", r"reduce"],
        ),
        solution="""
export function groupBy<T, K extends keyof T>(items: T[], key: K): Record<string, T[]> {
  const out: Record<string, T[]> = {};
  for (const item of items) {
    const k = String(item[key]);
    (out[k] ??= []).push(item);
  }
  return out;
}
""",
        expect="function groupBy<T, K extends keyof T>: Record<string, T[]>",
    ),
    Task(
        key="ts-union-narrowing", domain="typescript", difficulty=2, lang="pl",
        title="Zawężanie typów unii",
        prompt=(
            "Masz typ `type Shape = { kind: 'circle'; r: number } | { kind: 'square'; a: number };`. "
            "Napisz funkcję `area(shape: Shape): number` używając wyczerpującego switcha (exhaustive check "
            "z typem `never`).\n" + TS_ONLY
        ),
        max_tokens=700, kind="ts",
        evaluator=_ts_union_narrowing,
        solution="""
type Shape = { kind: 'circle'; r: number } | { kind: 'square'; a: number };

export function area(shape: Shape): number {
  switch (shape.kind) {
    case 'circle':
      return Math.PI * shape.r ** 2;
    case 'square':
      return shape.a ** 2;
    default: {
      const _exhaustive: never = shape;
      throw new Error(`nieznany kształt: ${_exhaustive}`);
    }
  }
}
""",
        expect="switch + never",
    ),
    Task(
        key="ts-utility-types", domain="typescript", difficulty=2, lang="pl",
        title="Utility types: Partial i Pick",
        prompt=(
            "Masz interfejs `User { id: number; name: string; email: string; createdAt: Date }`. "
            "Zdefiniuj typ `UserPatch` = wszystkie pola poza `id` i `createdAt`, opcjonalne. Użyj "
            "utility types (`Pick`/`Omit` i `Partial`).\n" + TS_ONLY
        ),
        max_tokens=400, kind="ts",
        evaluator=_ts_omit,
        solution="""
interface User { id: number; name: string; email: string; createdAt: Date }

type UserPatch = Partial<Omit<User, 'id' | 'createdAt'>>;
""",
        expect="Partial<Omit<User, 'id' | 'createdAt'>>",
    ),
    Task(
        key="ts-async-error", domain="typescript", difficulty=2, lang="pl",
        title="async/await i obsługa błędów",
        prompt=(
            "Napisz funkcję `fetchJson<T>(url: string): Promise<T>`, która pobiera URL przez `fetch`, "
            "rzuca błąd z kodem statusu, gdy `!res.ok`, i zwraca sparsowany JSON. Użyj generyka i `await`.\n"
            + TS_ONLY
        ),
        max_tokens=600, kind="ts",
        evaluator=_ts_fetch,
        solution="""
export async function fetchJson<T>(url: string): Promise<T> {
  const res = await fetch(url);
  if (!res.ok) {
    throw new Error(`HTTP ${res.status} dla ${url}`);
  }
  return (await res.json()) as T;
}
""",
        expect="fetch + !res.ok + throw + res.json()",
    ),
    Task(
        key="ts-hooks", domain="typescript", difficulty=2, lang="pl",
        title="React hook z typami",
        prompt=(
            "Napisz hook `useDebounced<T>(value: T, delayMs: number): T`, który zwraca wartość opóźnioną "
            "o `delayMs` i czyści poprzedni timer (`clearTimeout`). Pamiętaj o tablicy zależności.\n" + TS_ONLY
        ),
        max_tokens=700, kind="ts",
        evaluator=cs_static(
            required=[r"useState", r"useEffect", r"clearTimeout", r"setTimeout", r"\[\s*value\s*,\s*delayMs\s*\]"],
        ),
        solution="""
import { useEffect, useState } from 'react';

export function useDebounced<T>(value: T, delayMs: number): T {
  // F0468: generyczne T obejmuje funkcje, a React traktuje funkcję podaną
  // wprost do useState jako INICJALIZATOR, a do settera jako UPDATER —
  // dlatego obie pozycje opakowujemy w () => value.
  const [debounced, setDebounced] = useState(() => value);
  useEffect(() => {
    const id = setTimeout(() => setDebounced(() => value), delayMs);
    return () => clearTimeout(id);
  }, [value, delayMs]);
  return debounced;
}
""",
        expect="useState + useEffect + clearTimeout + () => value (funkcyjne T)",
    ),
    Task(
        key="ts-strict-null", domain="typescript", difficulty=1, lang="pl",
        title="strictNullChecks: bezpieczny dostęp",
        prompt=(
            "Napisz funkcję `greet`, która przyjmuje opcjonalne imię i zwraca powitanie, a gdy imienia "
            "brak — powitanie ogólne. Kod ma przechodzić `strictNullChecks` i nie używać operatora `!`.\n" + TS_ONLY
        ),
        max_tokens=400, kind="ts",
        evaluator=_ts_greet,
        solution="""
export function greet(name?: string): string {
  return `Cześć, ${name ?? 'gościu'}!`;
}
""",
        expect="?? lub if + brak '!'",
    ),
    Task(
        key="ts-type-guard", domain="typescript", difficulty=3, lang="pl",
        title="Type guard (predykat typu)",
        prompt=(
            "Napisz funkcję `isStringArray(x: unknown): x is string[]`, która sprawdza, że argument jest "
            "tablicą i każdy element jest stringiem.\n" + TS_ONLY
        ),
        max_tokens=500, kind="ts",
        evaluator=_ts_guard,
        solution="""
export function isStringArray(x: unknown): x is string[] {
  return Array.isArray(x) && x.every((v) => typeof v === 'string');
}
""",
        expect="x is string[] + Array.isArray + every",
    ),
]


def _ts_quality(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    bad = [k for k in ("any", "as any", "ts-ignore", "ts-expect-error") if k in body]
    typed = bool(re.search(r":\s*(string|number|boolean|\w+\[\])", text or ""))
    # 0,4 za „brak zakazanych konstrukcji" jest prawdziwe o dowolnym tekście —
    # „42" dostawało 0,4. Bez typów nie ma za co przyznać punktu.
    score = (0.6 if typed else 0.0) + (0.4 if (typed and not bad) else 0.0)
    return score, f"typy={typed}, zakazane konstrukcje={bad or 'brak'}"
