# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-v-tag-niestandardowy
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
"""yaml-v-tag-niestandardowy — YAML: własne tagi typów (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-v-tag-niestandardowy", domain="yaml", level=5, tags=["statyczna"],
             title="YAML: własne tagi typów (very hard)",
             prompt=(
                 "Plik zawiera `!include` i `!!binary` obok zwykłych wartości. Wyjaśnij, jak to "
                 "czytać i na co uważać przy bezpieczeństwie."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["tag", "tagi", "typ", "konstruktor"],
                 ["bezpieczn", "safe_load", "unsafe", "wykonania kodu", "kod"],
                 ["nieznan", "nieznany tag", "nieobsługiw", "nieobslugiw", "błąd", "blad"],
                 ["rozszerz", "rozszerzenia", "niestandard", "własn", "wlasn", "include"],
                 ["binary", "base64", "zdekodowan", "dekodowan", "bajt"],
             ]),
             solution=(
                 "`!!binary` to standardowy TAG typu — wartość jest w base64 i należy ją "
                 "ZDEKODOWAĆ. `!include` to tag NIESTANDARDOWY (rozszerzenie konkretnego narzędzia, "
                 "np. Ansible), a nie część specyfikacji YAML — zwykły parser zgłosi BŁĄD "
                 "nieznanego tagu. Bezpieczeństwo: wczytuj przez `safe_load`, bo parsery "
                 "obsługujące dowolne TAGI potrafią skonstruować obiekt i doprowadzić do WYKONANIA "
                 "KODU; nieznane tagi trzeba jawnie zarejestrować, a nie wyłączać walidację."
             ),
             expect="""!!binary = base64 do dekodowania, !include jest niestandardowy; safe_load, nie wykonuj tagów.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nieznan, nieznany tag, nieobsługiw, nieobslugiw, błąd, blad.""")
]


def fill() -> None:
    register(_T)
