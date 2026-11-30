# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rest-h-kod-204-a-200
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
"""rest-h-kod-204-a-200 — REST: 204 a 200 z pustym ciałem (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key='rest-h-kod-204-a-200', domain='rest', level=4, tags=["edge"],
             title='REST: 204 a 200 z pustym ciałem (H)',
             prompt='Endpoint usuwający zasób zwraca 200 z pustym ciałem. Dlaczego to problem dla klientów i jaka odpowiedź jest poprawna?',
             max_tokens=900,
             # F0495: pusty 200 jest DOZWOLONY przez HTTP — problem leży w kontrakcie
             # aplikacji, a idempotencja to ten sam skutek, nie ten sam status.
             evaluator=reject_specific_claim(must_have([
                 ['204', 'no content'],
                 ['dozwolon', 'dopuszcza', 'poprawny protok', 'nie łamie http', 'nie lamie http',
                  'content-length: 0', 'zerowej długości', 'zerowej dlugosci'],
                 ['content-length', 'content length', 'nagłówek', 'naglowek'],
                 ['idempotentn', 'idempotenc', 'ten sam stan', 'skutek'],
                 ['jaśniejsz', 'jasniejsz', 'czytelniejsz', 'zaleca', 'konwencj',
                  'kontrakt aplikacji', 'oczekiwanie aplikacji'],
             ]), ["sprzeczne z kontraktem", "lamie kontrakt", "200 wymaga ciala",
                   "200 musi miec cialo", "puste cialo jest bledem", "ten sam status",
                   "musi zwrocic ten sam kod", "musi dać 204", "musi dac 204"]),
             solution='Pusty 200 jest DOZWOLONY przez protokół HTTP (Content-Length: 0 to poprawna odpowiedź) — to nie błąd protokołu. Problem leży w KONTRAKCIE APLIKACJI: klient operacji usuwania spodziewa się jasnego „usunięto, nic do czytania", a pusty 200 kusi do parsowania ciała, którego nie ma — stąd błędy klientów. Dlatego ZALECANA odpowiedź to 204 NO CONTENT: bez ciała i bez Content-Length, klient wie, że nie czyta. Uwaga na DELETE: ma być IDEMPOTENTNY w sensie SKUTKU (ten sam stan końcowy), a nie kodu — drugie wywołanie może dać 404 i to nie narusza idempotencji.',
             expect="""Pusty 200 dozwolony przez HTTP; problem w kontrakcie aplikacji. Zalecane: 204; idempotencja to skutek, nie status.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: content-length, content length, nagłówek, naglowek.""")
]


def fill() -> None:
    register(_T)
