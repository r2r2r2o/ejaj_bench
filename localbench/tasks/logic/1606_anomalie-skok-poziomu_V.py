# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=anomalie-skok-poziomu
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""anomalie-skok-poziomu — Wykrywanie anomalii: zmiana poziomu w szeregu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.util import fold_diacritics
import re

def _level_shift_eval(text: str, _reference: str = "") -> tuple[float, str]:
    import re
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or "").lower())
    # Numer musi być przypisany do dnia, a nie do wartości obserwacji.
    day9 = bool(re.search(r"\b(?:dzien|dnia|dniu|dzien\s+nr)\s*(?:nr\s*)?(?:9(?:[.]|\b)|dziewiat\w*)|\b(?:9[.]?|dziewiat\w*)\s+(?:dzien|dnia|dniu)\b", body))
    if not day9:
        return 0.0, "początek zmiany to dzień 9"
    reasoning = must_have([["poziom", "skok", "zmian", "level shift"],
                           ["trwal", "utrzymuj", "kolejn", "nie wrac"],
                           ["outlier", "jednoraz", "pojedyncz"],
                           ["trend", "stopniow"]])
    return reasoning(text, _reference)

_T: list[Task] = [
    Task(key="anomalie-skok-poziomu", domain="anomalie", level=5,
             title="Wykrywanie anomalii: zmiana poziomu w szeregu",
             prompt=("Szereg dziennych zamówień: 120, 118, 125, 122, 119, 121, 124, 118, 400, 405, "
                     "398, 402, 396. Wskaż, od którego dnia zaczyna się anomalia, jaki to typ "
                     "i dlaczego NIE jest to pojedynczy outlier ani trend."),
             max_tokens=500,
             evaluator=_level_shift_eval,
             expect="Anomalia zaczyna się w dniu 9 (wartość 400). To zmiana poziomu (level shift), "
                    "nie outlier: wartości nie wracają do ~120, tylko utrzymują się na ~400 przez "
                    "kolejne dni. Nie jest to też trend, bo trend zmienia się stopniowo, a tu jest "
                    "skok i nowy stabilny poziom.",
             solution="Dzień 9 (400 zamiast ~120) to początek zmiany poziomu — poziom utrzymuje się "
                      "na ~400 przez wszystkie kolejne dni. Outlier byłby jednorazowy (powrót do "
                      "120), a trend stopniowy. Tu mamy skok i nową linię bazową, więc to level "
                      "shift, który zwykle oznacza zmianę systemu/cennika/ruchu.")
]


def fill() -> None:
    register(_T)
