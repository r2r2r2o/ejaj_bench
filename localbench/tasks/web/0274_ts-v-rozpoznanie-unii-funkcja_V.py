"""ts-v-rozpoznanie-unii-funkcja — TypeScript: unia funkcji i rozdzielenie parametrów

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="ts-v-rozpoznanie-unii-funkcja", domain="typescript", difficulty=4,
             title="TypeScript: unia funkcji i rozdzielenie parametrów",
             prompt=(
                 "Typ `type Fn = ((a: string) => string) | ((a: number) => number)`. Ktoś chce "
                 "wywołać wartość tego typu argumentem `string | number`. Wyjaśnij, dlaczego "
                 "kompilator odmawia, i zaproponuj dwie poprawki o różnej sile."
             ),
             max_tokens=650,
             # F0473: zawężenie SAMEGO argumentu nic nie daje — po `typeof x ===
             # 'string'` funkcja nadal może być tą liczbową (iloczyn możliwości:
             # string × number-fn). Trzeba zawęzić PARĘ (funkcja + argument).
             evaluator=reject_specific_claim(must_have([
                 ["kontrawariant", "contra", "parametr", "przyjmuje"],
                 ["przecięcie", "intersection", "&"],
                 ["pary", "parze", "parę", "dyskrymin", " tag", "tagowan", "razem",
                  "jednocześnie", "jednoczesnie", "równocześn", "rownooczesn",
                  "oba naraz", "i funkcję, i argument", "i funkcje, i argument"],
                 ["przeciążeni", "overload", "sygnatur"],
                 ["nigdy", "never", "niemożliw"],
                 ["bezpiecz", "sound", "unsound", "rzutowan", "as any", "as unknown"],
             # Wzorce BEZ diakrytyków (body jest foldowane, wzorce nie).
             ]), ["wystarczy zawez", "wystarczy sprawdz", "wystarczy typeof",
                   "sam argument wystarczy", "samo zawezenie argumentu",
                   "typeof x === .string. rozwiaz", "straznik typu rozwiaz"]),
             solution=(
                 "Parametry funkcji są KONTRAWARIANTNE: skoro wartość może przyjąć tylko string, "
                 "nie wolno podać liczby i odwrotnie — argument typu `string | number` nie pasuje "
                 "do żadnej gałęzi unii. Pułapka: zawężenie SAMEGO ARGUMENTU (`typeof x === "
                 "'string'`) NIC NIE DAJE — funkcja to osobna, nieotagowana wartość i po "
                 "sprawdzeniu argumentu nadal może być tą liczbową; iloczyn możliwości zawiera "
                 "parę string × number-fn. Poprawka silna: zawęzić PARĘ RAZEM — dyskryminowana "
                 "para (funkcja + argument z TAGIEM) albo jedna sygnatura przyjmująca oba typy "
                 "z rozdzieleniem wewnątrz. Poprawka słabsza: PRZECIĘCIE typów funkcji (OVERLOAD "
                 "sygnatur), które przyjmie oba argumenty — ale wewnątrz implementacja i tak "
                 "musi rozdzielić przypadki, bo parametr jest wtedy niemożliwy do obsłużenia "
                 "bez sprawdzenia (typ `never`). Trzecie wyjście, rzutowanie przez `as`, jest "
                 "UNSOUND i psuje bezpieczeństwo typów."
             ),
             expect="Kontrawariancja; zawężenie pary (nie samego argumentu) lub overload; rzutowanie unsound.")
]


def fill() -> None:
    register(_T)
