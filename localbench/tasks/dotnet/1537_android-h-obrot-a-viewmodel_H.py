"""android-h-obrot-a-viewmodel — Android: obrót ekranu a utrata stanu (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='android-h-obrot-a-viewmodel', domain='android', difficulty=3, tags=["edge", "statyczna"],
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
             expect='Obrót niszczy i odtwarza Activity: stan widoku ratuje onSaveInstanceState/Bundle, stan ekranu — ViewModel (przeżywa odtworzenie, nie zabicie procesu), trwałe dane — dysk.')
]


def fill() -> None:
    register(_T)
