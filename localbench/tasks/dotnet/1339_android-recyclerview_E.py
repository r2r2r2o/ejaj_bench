"""android-recyclerview — Android: RecyclerView — adapter i ViewHolder

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-recyclerview", domain="android", kind="text", difficulty=2,
             tags=["statyczna"],
             title="Android: RecyclerView — adapter i ViewHolder",
             prompt=("Opisz mechanizm listy z recyklingiem widoków w Androidzie: rolę trzech "
                     "współpracujących klas (dostawcy danych, opakowania pojedynczego wiersza, "
                     "klasy decydującej o układzie). Wyjaśnij, dlaczego zastąpił starszą listę "
                     "i co robi metoda powiadamiająca o zmianie jednego elementu."),
             max_tokens=1000,
             evaluator=must_have([
                 [["adapter"]],
                 [["viewholder", "view holder"]],
                 [["layoutmanager", "layout manager"]],
                 [["recykl", "reuse", "ponown", "basen", "pool"]],
                 [["notifyitemchanged", "notifyitem", "diffutil", "odswiez"]],
             ]),
             expect="Adapter dostarcza dane i tworzy/wiąże ViewHoldery; ViewHolder trzyma referencje "
                    "do widoków jednego wiersza; LayoutManager decyduje o układzie (Linear, Grid). "
                    "RecyclerView recyklinguje widoki zamiast tworzyć nowe (ListView tego nie robił "
                    "efektywnie). `notifyItemChanged(pos)` odświeża jeden wiersz; dla całych list "
                    "lepiej DiffUtil/ListAdapter.",
             solution="Adapter: dane + onCreateViewHolder/onBindViewHolder. ViewHolder: cache widoków "
                      "wiersza. LayoutManager: układ (Linear/Grid). RecyclerView recyklinguje "
                      "sceniczne widoki — stąd nazwa. notifyItemChanged odświeża jeden element, "
                      "DiffUtil/ListAdapter aktualizuje całą listę minimalnym kosztem.")
]


def fill() -> None:
    register(_T)
