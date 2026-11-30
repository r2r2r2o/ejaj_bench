# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-v-bledy-fleksyjne
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""pl-v-bledy-fleksyjne — Polski: błędne formy fleksyjne (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-v-bledy-fleksyjne", domain="polski", level=5, tags=["statyczna"],
             title="Polski: błędne formy fleksyjne (very hard)",
             prompt=(
                 'Wskaż błędy w: „wziąść”, „włanczać”, „w każdym bądz razie”, „tą książkę”. Wyjaśnij każdy i podaj regułę.'
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['wziąć', 'wziasc'],
                 ['włączać', 'wlaczac'],
                 ['bądź', 'w każdym razie'],
                 ['tę książkę', 'tę ksiażkę', 'biernik'],
                 ['nie istnieją', 'nie istnieje', 'nie ma takiej', 'błędn'],
             ]),
             solution=(
                 "„Wziąść” to błąd — poprawna forma to WZIĄĆ (bez ś). „Włanczać” to błąd — "
                 "poprawnie WŁĄCZAĆ (od „włączyć”). „W każdym BĄDŹ razie” pisze się przez „bądź” "
                 "(od „bądź”), a nie „bądz”. „TĄ książkę” też jest błędem w bierniku: poprawnie "
                 "TĘ książkę — „tą” jest formą narzędnika. Wspólny mianownik: to formy, które "
                 "NIE ISTNIEJĄ w odmianie, a upowszechniły się ze słuchu."
             ),
             expect="""wziąć, włączać, bądź razie, tę książkę — formy nieistniejące, utrwalone ze słuchu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie istnieją, nie istnieje, nie ma takiej, błędn.""")
]


def fill() -> None:
    register(_T)
