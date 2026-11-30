# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rest-u-idempotencja-put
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
"""rest-u-idempotencja-put — REST: PUT wysłany dwa razy tworzy dwa zasoby (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='rest-u-idempotencja-put', domain='rest',
             level=6,
             tags=[],
             title='REST: PUT wysłany dwa razy tworzy dwa zasoby (U)',
             prompt='Klient ponawia żądanie po timeoucie i w systemie powstają dwa zasoby. Metoda to PUT, a nie POST. Co jest niezgodne ze specyfikacją i jak to naprawić po stronie serwera?',
             max_tokens=1100,
             evaluator=must_have([
                 ['idempotentn', 'idempotencj'],
                 ['klucz', 'identyfikator', 'adres', 'uri'],
                 ['post', 'tworzy now'],
                 ['ten sam', 'ponown', 'ponownie', 'nadpisz', 'zastąp'],
             ]),
             solution='PUT jest z definicji IDEMPOTENTNY: dwa identyczne żądania powinny dać TEN SAM stan końcowy, a nie dwa zasoby. Jeśli serwer tworzy nowy zasób przy każdym żądaniu, to zachowuje się jak POST i łamie kontrakt. Naprawa: adres żądania (URI) musi wskazywać KLUCZ zasobu — przy ponowieniu serwer ma NADPISAĆ istniejący zasób o tym kluczu (albo zwrócić 409 przy konflikcie wersji), a nie utworzyć drugi. Jeśli klient nie zna klucza przed utworzeniem, powinien wygenerować go lokalnie (UUID) i wysłać w adresie albo w nagłówku idempotencji. POST pozostaje dla operacji tworzących nowy zasób bez znanego adresu — tam duplikaty trzeba deduplikować kluczem idempotencji.', expect="""PUT jest z definicji IDEMPOTENTNY: dwa identyczne żądania powinny dać TEN SAM stan końcowy, a nie dwa zasoby. Jeśli serwer tworzy nowy zasób przy każdym żądaniu, to zachowuje się jak POST i łamie kontrakt. Naprawa: adres żądania (URI) musi wskazywać KLUCZ zasobu — przy ponowieniu serwer ma NADPISAĆ istniejący zasób o tym kluczu (albo zwrócić 409 przy konflikcie wersji), a nie utworzyć drugi. Jeśli klient nie zna klucza przed utworzeniem, powinien wygenerować go lokalnie (UUID) i wysłać w adresie albo w nagłówku idempotencji. POST pozostaje dla operacji tworzących nowy zasób bez znanego adresu — tam duplikaty trzeba deduplikować kluczem idempotencji.""")
]


def fill() -> None:
    register(_T)
