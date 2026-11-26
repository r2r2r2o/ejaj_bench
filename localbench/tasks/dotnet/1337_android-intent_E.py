"""android-intent — Android: Intent jawny vs niejawny

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-intent", domain="android", kind="text", difficulty=2,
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
