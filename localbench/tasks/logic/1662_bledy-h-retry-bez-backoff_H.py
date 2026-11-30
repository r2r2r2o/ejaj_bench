# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bledy-h-retry-bez-backoff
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""bledy-h-retry-bez-backoff — Błędy: ponawianie bez odstępu (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='bledy-h-retry-bez-backoff', domain='bledy', level=4, tags=["edge"],
             title='Błędy: ponawianie bez odstępu (H)',
             prompt='Usługa odpowiada błędem 503 i ma tysiąc klientów ponawiających natychmiast. Co się stanie i jak zbudować poprawne ponawianie?',
             max_tokens=900,
             evaluator=must_have([
                 ['burza', 'storm', 'zalew', 'lawin', 'retry storm'],
                 ['backoff', 'ods', 'opóźnien', 'opoznien', 'wykładnicz', 'wykladnicz'],
                 ['jitter', 'losow'],
                 ['limit', 'budżet', 'circuit', 'przestan', 'przestań'],
             ]),
             solution='Natychmiastowe ponawianie przez wszystkich klientów tworzy BURZĘ PONOWIEŃ (retry storm): usługa po błędzie dostaje natychmiast drugie tyle żądań, więc nigdy nie wychodzi z przeciążenia — awaria się utrwala, zamiast się skończyć. Poprawne ponawianie ma cztery elementy: (1) BACKOFF — odstęp rosnący WYKŁADNICZO (1 s, 2 s, 4 s…); (2) JITTER — losowa składowa, żeby klienci nie ponawiali w tej samej chwili (bez tego wszyscy wracają synchronicznie); (3) LIMIT prób i całkowitego czasu — po którym błąd jest zgłaszany, a nie ponawiany w nieskończoność; (4) ponawiaj TYLKO błędy przejściowe (503, timeout) i tylko operacje IDEMPOTENTNE. Do tego CIRCUIT BREAKER po stronie klienta: gdy błędy są masowe, przestań wołać na chwilę, żeby dać usłudze wstać.',
             expect='Burza ponowień dusi usługę. Poprawnie: wykładniczy backoff + jitter + limit prób i czasu + ponawianie tylko błędów przejściowych i idempotentnych; circuit breaker.')
]


def fill() -> None:
    register(_T)
