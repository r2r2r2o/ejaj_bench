# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=android-recyclerview
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""android-recyclerview — Android: RecyclerView — adapter i ViewHolder

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-recyclerview", domain="android", kind="text", level=2,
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
