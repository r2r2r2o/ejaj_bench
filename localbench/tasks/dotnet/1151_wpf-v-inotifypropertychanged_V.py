# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wpf-v-inotifypropertychanged
# verifier_kind=consistency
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
"""wpf-v-inotifypropertychanged — WPF: widok nie reaguje na zmianę właściwości (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wpf-v-inotifypropertychanged', domain='wpf',
             level=5,
             tags=['statyczna'],
             title='WPF: widok nie reaguje na zmianę właściwości (V)',
             prompt='Pole zmienia się w kodzie, ale kontrolka na ekranie nie. Nie ma błędu wiązania. Co trzeba dodać, by widok się odświeżył?',
             max_tokens=950,
             evaluator=must_have([
                 ['inotifypropertychanged', 'propertychanged'],
                 ['nazw', 'kwargs', 'caller member', 'callermember'],
                 ['binding', 'właściwośc', 'wlasciwosc', 'właściwości', 'wlasciwosci'],
                 ['wywołać zdarzenie', 'wywolac zdarzenie', 'propertychanged z nazwą', 'setterze', 'seterze'],
             ]),
             solution='Wiązanie działa jednokierunkowo od modelu do widoku tylko wtedy, gdy model POWIADAMIA o zmianie. Trzeba zaimplementować INOTIFYPROPERTYCHANGED i w seterze każdej WŁAŚCIWOŚCI wywołać zdarzenie PropertyChanged z NAZWĄ tej właściwości. Nazwa musi się zgadzać — literówka w niepustej nazwie może sprawić, że widok nie odświeży się; null lub pusty ciąg oznacza zmianę wszystkich właściwości, choć wartość się zmieniła i żadnego błędu nie widać. Warto używać atrybutu CallerMemberName, żeby nazwę generował kompilator. Drugi powód milczenia: modyfikacja pola z pominięciem setera — wtedy zdarzenie nie jest wywoływane. Uwaga na kolekcje: dla listy potrzebne jest ObservableCollection, nie zwykła lista.',
             expect='Trzeba zaimplementować INotifyPropertyChanged i w seterze każdej właściwości wywołać zdarzenie PropertyChanged z NAZWĄ tej właściwości (CallerMemberName).')
]


def fill() -> None:
    register(_T)
