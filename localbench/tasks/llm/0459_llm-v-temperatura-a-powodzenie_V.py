# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-v-temperatura-a-powodzenie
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""llm-v-temperatura-a-powodzenie — LLM: temperatura a powtarzalność wyjścia (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='llm-v-temperatura-a-powodzenie', domain='llm',
             level=5,
             tags=[],
             title='LLM: temperatura a powtarzalność wyjścia (V)',
             prompt='Ta sama temperatura 0 nie daje identycznych odpowiedzi, a przy 0,9 model częściej wychodzi poza wymagany format. Co naprawdę robi temperatura i co ją ogranicza?',
             max_tokens=950,
             evaluator=must_have([
                 ['rozkład', 'rozklad', 'prawdopodobieństw', 'prawdopodobienstw', 'logit'],
                 ['próbkowan', 'probkowan', 'losow', 'deterministyczn'],
                 ['gramatyk', 'schemat', 'dekoder'],
                 ['obniż', 'obniz', 'szablon', 'walidacj'],
             ]),
             solution='Temperatura skaluje ROZKŁAD PRAWDOPODOBIEŃSTW nad następnym tokenem: niska wyostrza go w stronę najprawdopodobniejszego tokenu, wysoka spłaszcza i zwiększa LOSOWOŚĆ PRÓBKOWANIA. Dlatego 0 nie gwarantuje identycznych wyników — sprzęt, batching i niedokładność liczb zmiennoprzecinkowych sprawiają, że remisy bywają rozstrzygane różnie, a „0” to nadal próbkowanie z bardzo wąskiego rozkładu. Przy wysokiej temperaturze model częściej wybiera tokeny spoza oczekiwanego FORMATU, więc odpowiedź wychodzi z JSON-a. Ograniczenia formatu nie załatwia się temperaturą, tylko wymuszaniem na poziomie dekodera (gramatyka, schemat) albo OBniżeniem temperatury razem z walidacją i ponowieniem. Do zadań formatowych: niska temperatura plus szablon i sprawdzenie wyniku.',
             expect="""Temperatura skaluje ROZKŁAD PRAWDOPODOBIEŃSTW nad następnym tokenem: niska wyostrza go w stronę najprawdopodobniejszego tokenu, wysoka spłaszcza i zwiększa LOSOWOŚĆ PRÓBKOWANIA.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: gramatyk, schemat, dekoder, obniż, obniz, szablon, walidacj.""")
]


def fill() -> None:
    register(_T)
