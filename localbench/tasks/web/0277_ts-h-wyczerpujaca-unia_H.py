"""ts-h-wyczerpujaca-unia — TypeScript: wyczerpujący switch

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ts-h-wyczerpujaca-unia", domain="typescript", difficulty=3, tags=["edge", "statyczna"],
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
             expect="default z przypisaniem do never daje błąd przy nowym wariancie.")
]


def fill() -> None:
    register(_T)
