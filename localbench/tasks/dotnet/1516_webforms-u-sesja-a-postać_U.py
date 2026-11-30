# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=webforms-u-sesja-a-postać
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
"""webforms-u-sesja-a-postać — WebForms: dane z formularza giną przy powrocie (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='webforms-u-sesja-a-postać', domain='webforms',
             level=6,
             tags=['statyczna'],
             title='WebForms: dane z formularza giną przy powrocie (U)',
             prompt='Użytkownik wraca przyciskiem wstecz i wysyła formularz ponownie, a dane są nieaktualne albo pojawia się ostrzeżenie o ponownym przesłaniu. Jak to obsłużyć poprawnie?',
             max_tokens=1100,
             evaluator=must_have([
                 ['postback', 'post-a', 'post'],
                 ['prg', 'post-redirect-get', 'przekierowania'],
                 ['przycisk wstecz', 'odświeżenie', 'odswiezenie'],
                 ['znacznik przetworzenia', 'już się wykonała', 'juz sie wykonala'],
             ]),
             solution='Po ponownym przesłaniu (POSTBACK) przeglądarka wysyła te same dane jeszcze raz, bo poprzednia odpowiedź była wynikiem POST-a, a nie przekierowania. Rozwiązanie to wzorzec PRG (Post-Redirect-Get): po udanym przetworzeniu formularza zrobić PRZEKIEROWANIE, a wynik pokazać na osobnym żądaniu GET. Wtedy przycisk wstecz nie powtarza POST-a, a odświeżenie nie wysyła danych ponownie. Dane jednorazowe trzeba zabezpieczyć — ViewState i SESJA mogą je odtworzyć, ale nie powinny, jeśli formularz został już przetworzony; warto zapisywać znacznik przetworzenia albo jednorazowy token. Dodatkowo: przy ponownym POST należy sprawdzić, czy operacja już się wykonała, i nie wykonywać jej drugi raz.', expect="""Po ponownym przesłaniu (POSTBACK) przeglądarka wysyła te same dane jeszcze raz, bo poprzednia odpowiedź była wynikiem POST-a, a nie przekierowania. Rozwiązanie to wzorzec PRG (Post-Redirect-Get): po udanym przetworzeniu formularza zrobić PRZEKIEROWANIE, a wynik pokazać na osobnym żądaniu GET. Wtedy przycisk wstecz nie powtarza POST-a, a odświeżenie nie wysyła danych ponownie. Dane jednorazowe trzeba zabezpieczyć — ViewState i SESJA mogą je odtworzyć, ale nie powinny, jeśli formularz został już przetworzony; warto zapisywać znacznik przetworzenia albo jednorazowy token. Dodatkowo: przy ponownym POST należy sprawdzić, czy operacja już się wykonała, i nie wykonywać jej drugi raz.""")
]


def fill() -> None:
    register(_T)
