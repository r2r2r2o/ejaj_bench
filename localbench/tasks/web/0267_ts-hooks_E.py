# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ts-hooks
# verifier_kind=exec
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
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""ts-hooks — React hook z typami

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import cs_static, Task, register

TS_ONLY = "Zwróć tylko kod TypeScript w bloku ```ts, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="ts-hooks", domain="typescript", level=2, lang="pl",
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
        expect="""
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
    )
]


def fill() -> None:
    register(_T)
