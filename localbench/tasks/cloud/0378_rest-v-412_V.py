# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rest-v-412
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
"""rest-v-412 — REST: ETag i warunkowe żądania (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rest-v-412", domain="rest", level=5, tags=["statyczna"],
             title="REST: ETag i warunkowe żądania (very hard)",
             prompt=(
                 "Klient robi GET, dostaje `ETag: \"v1\"`. Potem wysyła PUT z warunkiem "
                 "zgodności na \"v1\", ale zasób zmienił się w międzyczasie na \"v2\".\n"
                 "a) Jaki kod statusu dostanie i dlaczego?\n"
                 "b) Co może zrobić, żeby uniknąć cichej utraty zmian?\n"
                 "c) Czym warunek zgodności różni się od warunku różności?\n"
                 "d) Jaką rolę gra tu kod 409?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["412", "precondition"],
                 ["etag"],
                 ["if-match", "if-none-match"],
                 ["409", "konflikt", "conflict"],
                 ["utracon", "lost update", "nadpis", "wyścig", "wyscig"],
             ]),
             solution=(
                 'a) 412 Precondition Failed — warunek `If-Match: "v1"` nie jest '
                 'spełniony, bo aktualny ETag to "v2".\n'
                 'b) Pomaga pobrać ponownie GET (świeży ETag), pokazać konflikt '
                 'użytkownikowi, albo użyć `If-Unmodified-Since`/wersji w treści.\n'
                 'c) `If-Match` wymaga ZGODNOŚCI (optymistyczna blokada — chroni przed nadpisaniem '
                 'utratą aktualizacji); `If-None-Match` wymaga RÓŻNOŚCI (używane do '
                 'cache: 304 Not Modified).\n'
                 'd) `409 Conflict` to alternatywa semantyczna: serwer zgłasza konflikt '
                 'stanu; 412 jest bardziej precyzyjne, bo dotyczy warunku nagłówka.'
             ),
             expect="""412; If-Match chroni przed lost update; 409 jako alternatywa.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: etag.""")
]


def fill() -> None:
    register(_T)
