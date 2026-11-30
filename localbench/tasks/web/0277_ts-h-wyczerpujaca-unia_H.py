# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ts-h-wyczerpujaca-unia
# verifier_kind=rubric_judge
# execution_requirement=none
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
"""ts-h-wyczerpujaca-unia — TypeScript: wyczerpujący switch

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ts-h-wyczerpujaca-unia", domain="typescript", level=4, tags=["edge", "statyczna"],
             title="TypeScript: wyczerpujący switch",
             prompt=(
                 "Masz unię trzech wariantów rozróżnianych polem `kind`. Funkcja ma obsłużyć "
                 "wszystkie, a kompilator ma zgłosić błąd, gdy dojdzie czwarty wariant. Opisz technikę."
             ),
             max_tokens=600,
             # F0471: prompt prosi o TECHNIKĘ, nie o switch — równoważny
             # łańcuch if-else z never na końcu jest tak samo wyczerpujący.
             evaluator=must_have([
                 ["never"],
                 ["default", "assertnever", "assert never", "ostatni else", "ostatnim else",
                  "końcowy else", "koncowy else", "na końcu łańcucha", "na koncu lancucha"],
                 ["switch", "if (", "if(", "łańcuch if", "lancuch if", "warunek if", "warunek `if`", "kaskad",
                  "else if", "elseif"],
                 ["błąd kompilacji", "nie skompiluje", "exhaustive", "wyczerpuj"],
             ]),
             solution=(
                 "W gałęzi `default` (albo w funkcji pomocniczej) przypisujemy zmienną do typu "
                 "`never`: `const _exhaustive: never = shape;`. Dopóki `switch` obsługuje "
                 "wszystkie warianty, kompilator zawęża typ do `never` i przypisanie przechodzi. "
                 "Gdy dojdzie czwarty wariant, w `default` zostaje niezawężony typ i pojawia się "
                 "BŁĄD KOMPILACJI — to mechanizm wyczerpującego sprawdzenia (exhaustive check). "
                 "Wariant z funkcją `assertNever(x: never): never` daje czytelniejszy komunikat w "
                 "czasie wykonania. Równoważna technika to ŁAŃCUCH IF-ELSE: `if (s.kind === 'a') "
                 "... else if (s.kind === 'b') ... else { assertNever(s); }` — w OSTATNIM ELSE "
                 "typ też zawęża się do `never`, więc nowy wariant też daje błąd kompilacji."
             ),
             expect="""default z przypisaniem do never daje błąd przy nowym wariancie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: switch, if (, if(, łańcuch if, lancuch if, warunek if, warunek `if`, kaskad, else if, elseif, błąd kompilacji, nie skompiluje, exhaustive, wyczerpuj.""")
]


def fill() -> None:
    register(_T)
