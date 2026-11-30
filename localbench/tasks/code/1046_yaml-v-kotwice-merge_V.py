# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-v-kotwice-merge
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""yaml-v-kotwice-merge — YAML: kotwice, aliasy i merge key (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-v-kotwice-merge", domain="yaml", level=5, tags=["statyczna"],
             title="YAML: kotwice, aliasy i merge key (very hard)",
             prompt=(
                 "Dokument:\n"
                 "`defaults: &d {timeout: 30, retries: 3}`\n"
                 "`prod: {<<: *d, timeout: 60}`\n"
                 "a) Ile wynosi liczba ponowień w `prod`?\n"
                 "b) Ile wynosi limit czasu w `prod` i dlaczego właśnie tyle?\n"
                 "c) Czym różni się `&` od `*` w tym dokumencie?\n"
                 "d) Co się dzieje, gdy scalasz dwie mapy z tym samym kluczem?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["retries: 3", "retries = 3", "retries 3", "trzy próby", "trzy proby"],
                 ["timeout: 60", "timeout 60", "sześćdziesiąt", "szescdziesiat"],
                 ["nadpis", "wygrywa", "ma priorytet", "przesłania", "przeslania"],
                 ["kotwic", "kotwica", "definiuje", "definiuj"],
                 ["alias", "referencj", "odwołuj", "odwoluj"],
             ]),
             solution=(
                 'a) `retries: 3` — pochodzi z mapy `defaults` przez `<<: *d`.\n'
                 'b) `timeout: 60` — klucz podany wprost w `prod` wygrywa z wartością '
                 'ze scalanej mapy (merge nie nadpisuje istniejących kluczy).\n'
                 'c) Kotwica (`&d`) DEFINIUJE wartość i nadaje jej nazwę; alias (`*d`) '
                 'to odwołanie do tej definicji (referencja, nie kopia w tekście).\n'
                 'd) Przy scalaniu klucz z mapy WYRAŹNEJ ma priorytet nad kluczem '
                 'ze scalanej. Przy `<<: [*a, *b]` pierwsza mapa ma pierwszeństwo nad późniejszą. '
                 'Powtarzane klucze `<<` są nieprzenośne: mapy YAML wymagają unikalnych kluczy, '
                 'a zachowanie zależy od parsera.'
             ),
             expect="""retries=3, timeout=60 (jawny wygrywa); kotwica definiuje, alias referuje.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: retries: 3, retries = 3, retries 3, trzy próby, trzy proby, timeout: 60, timeout 60, sześćdziesiąt, szescdziesiat.""")
]


def fill() -> None:
    register(_T)
