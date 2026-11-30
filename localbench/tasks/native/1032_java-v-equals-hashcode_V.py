# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=java-v-equals-hashcode
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""java-v-equals-hashcode — Java: obiekt znika ze zbioru (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='java-v-equals-hashcode', domain='java',
             level=5,
             tags=[],
             title='Java: obiekt znika ze zbioru (V)',
             prompt='Obiekt wstawiony do HashSet nie daje się znaleźć po zmianie jednego pola. Sprawdzenie zawierania zwraca fałsz. Co jest przyczyną i jaki kontrakt został złamany?',
             max_tokens=950,
             evaluator=must_have([
                 ['hashcode', 'hash code', 'kod mieszaj', 'kod hash'],
                 ['equals'],
                 ['musi być spójny', 'spojny z equals', 'spójny z equals'],
                 ['niemutowaln', 'mutacj', 'mutowaln', 'pol final', 'record'],
             ]),
             solution='HashSet najpierw liczy HASHCODE, żeby wybrać kubełek, a dopiero potem porównuje przez EQUALS wewnątrz kubełka. Jeśli pole uczestniczy w hashCode, to po ZMIANIE obiektu zmienia się jego hash, a obiekt siedzi w kubełku wyliczonym dla starej wartości — szukanie idzie do innego kubełka i nic nie znajduje, choć obiekt w zbiorze jest. To złamanie KONTRAKTU: równa się hashCode dla obiektów równych musi być SPÓJNY z equals, a klucz w strukturze mieszającej musi być NIEMUTOWALNY w zakresie pól użytych w hashCode. Naprawa: klucze niemutowalne (record, klasa z polami final) albo usuwanie i ponowne wstawianie po zmianie. Ten sam problem dotyczy HashMap i kluczy z mutowalnym polem.',
             expect="""HashSet najpierw liczy HASHCODE, żeby wybrać kubełek, a dopiero potem porównuje przez EQUALS wewnątrz kubełka.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: musi być spójny, spojny z equals, spójny z equals, niemutowaln, mutacj, mutowaln, pol final, record.""")
]


def fill() -> None:
    register(_T)
