# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=android-h-obrot-a-viewmodel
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""android-h-obrot-a-viewmodel — Android: obrót ekranu a utrata stanu (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='android-h-obrot-a-viewmodel', domain='android', level=4, tags=["edge", "statyczna"],
             title='Android: obrót ekranu a utrata stanu (H)',
             prompt='Po obrocie ekranu wprowadzony tekst znika, choć EditText ma zapisany stan. Co decyduje o odtworzeniu i kiedy ViewModel jest lepszy?',
             max_tokens=900,
             evaluator=must_have([
                 ['niszczy i odtwarza activity', 'cykl życia', 'cykl zycia'],
                 ['odtworz', 'recreat', 'niszcz', 'wyniszcz'],
                 ['onsaveinstancestate', 'saveinstancestate', 'instancestate', 'bundle'],
                 ['savedstatehandle', 'przeżywa zmianę konfiguracji', 'przezywa zmiane konfiguracji'],
             ]),
             solution='Przy zmianie konfiguracji (obrót, zmiana języka, tryb ciemny) system NISZCZY i ODTWARZA Activity — to nie jest błąd, a normalny cykl życia. Stan interfejsu przechowuje się w onSaveInstanceState (Bundle), a EditText z android:id robi to automatycznie; pola bez id albo dane własne trzeba zapisać RĘCZNIE. Bundle jest jednak mały i przetrwa tylko odtworzenie procesu — nie nadaje się na duże dane ani na stan biznesowy. ViewModel przeżywa zmianę konfiguracji (jest przywiązany do Activity do czasu jej definitywnego zakończenia) i nadaje się do logiki oraz danych z sieci, ale NIE przeżywa zabicia procesu — do tego jest SavedStateHandle. Reguła: Bundle na ulotny stan widoku, ViewModel na stan ekranu, baza/dysk na trwałe dane.',
             expect="""Obrót niszczy i odtwarza Activity: stan widoku ratuje onSaveInstanceState/Bundle, stan ekranu — ViewModel (przeżywa odtworzenie, nie zabicie procesu), trwałe dane — dysk.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: savedstatehandle, przeżywa zmianę konfiguracji, przezywa zmiane konfiguracji.""")
]


def fill() -> None:
    register(_T)
