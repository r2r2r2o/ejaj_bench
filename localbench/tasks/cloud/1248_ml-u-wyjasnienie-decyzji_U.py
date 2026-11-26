"""ml-u-wyjasnienie-decyzji — ML: model odmawia kredytu i nikt nie umie powiedzieć dlaczego

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ml-u-wyjasnienie-decyzji", domain="ml", difficulty=5,
             tags=["statyczna"],
             title="ML: model odmawia kredytu i nikt nie umie powiedzieć dlaczego",
             prompt=(
                 "Decyzje modelu trzeba uzasadniać osobom, których dotyczą. Opisz, jak uzyskać "
                 "wyjaśnienie i gdzie jest granica jego wiarygodności."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["cech", "wpływ", "wplyw", "udział", "udzial", "ważnośc", "waznos", "atrybucj"],
                 ["lokaln", "dla tego przypadku", "per przypadek", "konkretn", "pojedyncz"],
                 ["korelacj", "przyczynow", "nie znaczy", "nie oznacza", "wiarygodn", "ogranicz"],
                 ["prostsz", "interpretowaln", "drzewo decyzyjn", "reguł", "regul", "model zastępczy", "model zastepczy"],
                 ["stałość", "stabiln", "stabilnosc", "powtarzaln", "różni", "rozni", "zgodn", "spójn", "spojn"],
             ]),
             solution=(
                 "Wyjaśnienie LOKALNE pokazuje, które CECHY i z jakim WPŁYWEM zadziałały w "
                 "konkretnym przypadku; istnieją też metody globalne opisujące cały model. "
                 "Granice są jednak poważne: (1) wyjaśnienie opiera się na modelu, a nie na "
                 "świecie — wskazanie cechy nie jest dowodem PRZYCZYNOWOŚCI; (2) przy "
                 "współliniowych cechach wpływ bywa rozdzielany arbitralnie, więc dwa uruchomienia "
                 "mogą dać różne udziały — potrzebna ocena STABILNOŚCI (powtarzalność "
                 "wyjaśnienia); (3) wyjaśnienie modelu przybliżonego nie musi odpowiadać "
                 "rzeczywistemu modelowi. Środki zaradcze: stosować prostsze modele "
                 "INTERPRETOWALNE, gdy decyzje wymagają uzasadnienia, weryfikować wyjaśnienia z "
                 "ekspertem domenowym, dokumentować wersję modelu i metodę wyjaśniania, bo "
                 "wyjaśnienie zależy od wersji. Prawnie i etycznie wyjaśnienie musi być zrozumiałe "
                 "dla odbiorcy, a nie tylko technicznie poprawne."
             ),
             expect="Atrybucja cech lokalna; brak przyczynowości, niestabilność przy współliniowości, prostsze modele i weryfikacja.")
]


def fill() -> None:
    register(_T)
