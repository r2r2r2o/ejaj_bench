# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ef-v-tracking-a-projekcja
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=bazy_orm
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
"""ef-v-tracking-a-projekcja — EF: encja śledzona a projekcja (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='ef-v-tracking-a-projekcja', domain='entityframework',
             level=5,
             tags=['statyczna'],
             title='EF: encja śledzona a projekcja (V)',
             prompt='Zapytanie pobiera encje, modyfikuje je lokalnie dla raportu, a przy zapisie zmiany trafiają do bazy. Jak pobrać dane bez skutków ubocznych i kiedy to nie wystarcza?',
             max_tokens=950,
             # F0410: projekcja wystarcza tylko SKALARNA — encje w projekcji
             # SĄ ŚLEDZONE (g5); prompt wprost pyta, kiedy nie wystarcza.
             evaluator=must_have([
                 ['asnotracking', 'no-tracking', 'no tracking'],
                 ['tracking', 'śledzen', 'sledzen'],
                 ['projekcj', 'select', 'dto', 'anonimow'],
                 ['savechanges', 'zapis', 'modyfikacj', 'modyfikacj'],
                 ['całe encje', 'cale encje', 'całych encjach', 'calych encjach',
                  'materializuje', 'są śledzone', 'sa sledzone', 'nie wystarcza',
                  'skalarów', 'skalarow', 'tylko skalary', 'po stronie serwera',
                  'śledzone gdzie indziej', 'już śledzone'],
             ]),
             solution='Domyślnie EF ŚLEDZI pobrane encje, więc każda zmiana właściwości jest wykrywana i przy najbliższym ZAPISIE trafia do bazy — także wtedy, gdy chodziło tylko o raport. Rozwiązanie pierwsze: ASNOTRACKING dla odczytu, który nie ma nic zapisywać. Drugie, mocniejsze: PROJEKCJA do DTO (albo typu anonimowego) z samych SKALARÓW, liczona po stronie serwera — wtedy nie powstają encje śledzone i pobierane są tylko potrzebne kolumny. Ale projekcja NIE WYSTARCZA, gdy materializuje CAŁE ENCJE (np. `Select(a => new R { Autor = a })` albo encja w typie anonimowym) — takie encje SĄ ŚLEDZONE jak zwykle; ani gdy zmiany są już śledzone gdzie indziej (ten sam kontekst). Wtedy rozdziel model odczytu od modelu zapisu. Zasada: śledzenie włączać świadomie, a raporty pisać na projekcjach — ale tylko skalarnych.',
             expect='Domyślnie EF ŚLEDZI pobrane encje (ZAPIS trafia do bazy); ASNOTRACKING albo projekcja SKALARNA; encje w projekcji SĄ ŚLEDZONE — wtedy nie wystarcza.')
]


def fill() -> None:
    register(_T)
