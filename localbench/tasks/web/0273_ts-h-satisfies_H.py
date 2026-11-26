"""ts-h-satisfies — TypeScript: `satisfies` zamiast adnotacji

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ts-h-satisfies", domain="typescript", difficulty=3, tags=["edge", "statyczna"],
             title="TypeScript: `satisfies` zamiast adnotacji",
             prompt=(
                 "Masz `const cfg = { retries: 3, mode: 'fast' }`. Chcesz, by klucze były "
                 "sprawdzone względem typu, ale typy wartości pozostały zawężone do literałów. "
                 "Napisz deklarację i wyjaśnij, czego nie da się osiągnąć samą adnotacją typu."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["satisfies", "satisfies Record", "satisfies{"],
                 ["literal", "literał", "3", "fast"],
                 ["szersz", "szerszy typ", "number", "string"],
                 ["adnotacj", "annotat", ": record", "typing"],
                 ["utrac", "gubi", "traci", "rozszerz"],
             ]),
             solution=(
                 "const cfg = { retries: 3, mode: 'fast' } as const satisfies Record<string, number | string>;\n\n"
                 "Adnotacja `: Record<string, number | string>` sprawdza klucze, ale ROZSZERZA typy "
                 "wartości do szerszego `number`/`string` i traci informację, że `mode` to "
                 "dokładnie literał 'fast'. `satisfies` weryfikuje zgodność bez UTRATY zawężenia: "
                 "`cfg.mode` pozostaje literałem 'fast', a `cfg.retries` liczbą 3. Samo `as const` "
                 "bez `satisfies` nie sprawdzi zgodności z typem."
             ),
             expect="satisfies zachowuje literały; adnotacja je rozszerza.")
]


def fill() -> None:
    register(_T)
