# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gcp-v-iam-dziedziczenie
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""gcp-v-iam-dziedziczenie — GCP: odmowa mimo roli odziedziczonej z organizacji (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='gcp-v-iam-dziedziczenie', domain='gcp',
             level=5,
             tags=['statyczna'],
             title='GCP: odmowa mimo roli odziedziczonej z organizacji (V)',
             prompt='Użytkownik ma rolę w organizacji, a w projekcie i tak dostaje odmowę. Jak działa dziedziczenie uprawnień i co może odebrać dostęp mimo roli?',
             max_tokens=950,
             evaluator=must_have([
                 ['hierarchii', 'organizacja, foldery, projekt'],
                 ['folder', 'projekt, zasób', 'zasob'],
                 ['deny', 'polityki odmowy', 'polityka odmowy', 'warunku przypiętego'],
                 ['pierwszeństwo', 'pierwszenstwo', 'sumują', 'zezwolenia się sumują'],
             ]),
             solution='Uprawnienia w GCP DZIEDZICZĄ się z góry hierarchii: organizacja, foldery, projekt, zasób — i suma obowiązuje w dół. Rola nadana w ORGANIZACJI powinna działać w projekcie, więc odmowa musi pochodzić z dodatkowego mechanizmu: polityki ODMOWY (deny), która ma pierwszeństwo przed zezwoleniami; WARUNKU przypiętego do roli (np. ograniczenie czasu albo źródła); albo braku wymaganego uprawnienia w roli. Węższa rola na niższym poziomie nie usuwa odziedziczonego zezwolenia. Sprawdzenie: przejrzeć skuteczne uprawnienia i polityki odmowy w całej ścieżce od organizacji do zasobu, a nie tylko w projekcie. Zasada: zezwolenia się sumują, ale ODMOWY mają pierwszeństwo, dlatego „mam rolę” nie znaczy „mam dostęp”.',
             expect="""Uprawnienia w GCP DZIEDZICZĄ się z góry hierarchii: organizacja, foldery, projekt, zasób — i suma obowiązuje w dół.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: deny, polityki odmowy, polityka odmowy, warunku przypiętego, pierwszeństwo, pierwszenstwo, sumują, zezwolenia się sumują.""")
]


def fill() -> None:
    register(_T)
