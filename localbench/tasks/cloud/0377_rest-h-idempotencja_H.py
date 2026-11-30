# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rest-h-idempotencja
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
"""rest-h-idempotencja — REST: idempotencja a bezpieczeństwo (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rest-h-idempotencja", domain="rest", level=4, tags=["edge", "statyczna"],
             title="REST: idempotencja a bezpieczeństwo (hard)",
             prompt=(
                 "Rozważ pięć metod HTTP: pobieranie, tworzenie, zamiana całego zasobu, "
                 "usuwanie, częściowa modyfikacja.\n"
                 "a) Które nie zmieniają stanu serwera? Podaj ich nazwy.\n"
                 "b) Które dają ten sam stan przy wielokrotnym wywołaniu?\n"
                 "c) Czy drugie kryterium pociąga za sobą pierwsze? Uzasadnij przykładem."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["get i head", "get, head", "metody bezpieczn"],
                 ["zmienia stan", "bezpieczn", "nie zmieniaja"],
                 ["post", "patch"],
                 ["delete", "put"],
             ]),
             solution=(
                 'a) Bezpieczne (nie zmieniają stanu): GET, HEAD, OPTIONS.\n'
                 'b) Idempotentne: GET, HEAD, PUT, DELETE, OPTIONS. POST i PATCH nie są '
                 'idempotentne (POST tworzy nowy zasób przy każdym wywołaniu).\n'
                 'c) NIE — DELETE jest idempotentny, ale nie bezpieczny: zmienia stan '
                 '(usuwa zasób). Idempotencja znaczy „wielokrotne wywołanie daje ten sam '
                 'stan”, bezpieczeństwo — „w ogóle nie zmienia stanu”.'
             ),
             expect="""Safe: GET/HEAD; idempotentne: +PUT/DELETE; DELETE idempotentny, ale nie safe.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: get i head, get, head, metody bezpieczn, zmienia stan, bezpieczn, nie zmieniaja, post, patch.""")
]


def fill() -> None:
    register(_T)
