"""ts-hooks — React hook z typami

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import cs_static, Task, register

TS_ONLY = "Zwróć tylko kod TypeScript w bloku ```ts, bez wyjaśnień."

_T: list[Task] = [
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
    )
]


def fill() -> None:
    register(_T)
