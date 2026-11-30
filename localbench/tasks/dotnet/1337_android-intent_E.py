# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=android-intent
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""android-intent — Android: Intent jawny vs niejawny

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-intent", domain="android", kind="text", level=2,
             tags=["statyczna"],
             title="Android: Intent jawny vs niejawny",
             prompt=("W Androidzie jedno żądanie uruchomienia komponentu wskazuje konkretną klasę, "
                     "a inne opisuje tylko czynność do wykonania. Wyjaśnij różnicę, podaj przykład "
                     "każdego wariantu i powiedz, po co w manifeście deklaruje się dopasowanie "
                     "czynności i kategorii. Podaj nazwy obu wariantów."),
             max_tokens=900,
             evaluator=must_have([
                 [["jawn", "explicit"]],
                 [["niejawn", "implicit"]],
                 [["intent-filter", "filtr", "action", "category"]],
                 [["akcj", "action", "klasa", "class", "componentname"]],
             ]),
             expect="Jawny Intent wskazuje konkretną klasę (`Intent(this, DetailActivity::class.java)`) "
                    "— w aplikacji. Niejawny opisuje akcję (`ACTION_SEND`, `ACTION_VIEW`) i system "
                    "wybiera pasującą aplikację. `<intent-filter>` w manifeście deklaruje, na jakie "
                    "akcje/typy dana aplikacja odpowiada — bez niego niejawny Intent jej nie znajdzie.",
             solution="Jawny: konkretny komponent (klasa Activity), używany wewnątrz aplikacji. "
                      "Niejawny: akcja + dane (ACTION_VIEW z Uri), system dobiera aplikację. "
                      "intent-filter w manifeście deklaruje obsługiwane akcje — inaczej niejawny "
                      "Intent nie trafi do naszej aplikacji.")
]


def fill() -> None:
    register(_T)
