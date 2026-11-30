# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wpf-h-tryb-wiazania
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
"""wpf-h-tryb-wiazania — WPF: tryb wiązania a źródło (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wpf-h-tryb-wiazania', domain='wpf', level=4, tags=["edge", "statyczna"],
             title='WPF: tryb wiązania a źródło (H)',
             prompt='Pole tekstowe edytuje właściwość, ale widok nie odświeża się po zmianie z kodu, a UpdateSourceTrigger zmieniono na PropertyChanged. Co jest przyczyną?',
             max_tokens=900,
             evaluator=must_have([
                 ['inotifypropertychanged', 'implementować', 'implementowac', 'podnosić zdarzenie', 'podnosic zdarzenie'],
                 ['tryb', 'twoway', 'w jedną', 'oneway'],
                 ['kierunku kontrolka', 'kierunek od kontrolki', 'nie wpływa na kierunek', 'nie wplywa na kierunek'],
                 ['datacontext', 'źródł', 'zrodl', 'bindowan'],
             ]),
             solution='Zmiana UpdateSourceTrigger reguluje tylko kierunek OD KONTROLKI DO ŹRÓDŁA (kiedy edycja trafia do właściwości) — nie wpływa na kierunek odwrotny. Aby widok odświeżał się po zmianie właściwości z KODU, klasa źródła musi implementować INotifyPropertyChanged i podnosić zdarzenie PropertyChanged, a wiązanie musi mieć tryb co najmniej TwoWay albo OneWay (domyślny dla TextBox to TwoWay). Drugi częsty powód: zmieniono POLA, a nie właściwości, albo wymieniono zagnieżdżoną właściwość CLR źródła bez jej powiadomienia. Bezpośrednie przypisanie FrameworkElement.DataContext jest zmianą dependency property i samo odświeża zależne wiązania. Diagnostyka: w Output okna Visual Studio ustaw „WPF Trace Settings → Data Binding” na Warning. Warto też pamiętać, że INotifyPropertyChanged nie powiadomi o zmianach wewnątrz kolekcji — do tego służy ObservableCollection.',
             expect='UpdateSourceTrigger dotyczy tylko kierunku kontrolka→źródło. Odświeżanie z kodu wymaga INotifyPropertyChanged, właściwości (nie pól) i trybu TwoWay/OneWay.')
]


def fill() -> None:
    register(_T)
