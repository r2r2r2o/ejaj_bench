"""webforms-u-migracja-na-nowoczesny-stos — WebForms: duża aplikacja do przepisania etapami

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-u-migracja-na-nowoczesny-stos", domain="webforms", difficulty=5,
             tags=["statyczna"],
             title="WebForms: duża aplikacja do przepisania etapami",
             prompt=(
                 "Firma ma rozbudowaną aplikację WebForms i chce ją stopniowo przenosić na nowszy "
                 "stos. Opisz strategię, wskaż kolejność kroków i ryzyka, których nie da się "
                 "uniknąć."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["etap", "krok", "stopniow", "inkrementaln", "po kolei", "fragment"],
                 ["współistnien", "wspolistnien", "obok", "równolegle", "rownolegle", "hybryd"],
                 ["logik", "warstw", "wydziel", "oddziel", "biznesow"],
                 ["uwierzytelnien", "sesj", "tożsamośc", "tozsamosc", "wspóln", "wspoln", "nagłów", "naglow"],
                 ["test", "regresj", "zachowan", "charakterystyk", "pokryc", "pomiar"],
             ]),
             solution=(
                 "Strategia: migracja INKREMENTALNA, FRAGMENT po FRAGMENCIE, z WSPÓŁISTNIENIEM "
                 "starzenia i nowego stosu (HYBRYDA) przez długi czas — próba przepisania „na raz” "
                 "to niemal zawsze porażka. Kolejność: (1) WYDZIELIĆ LOGIKĘ biznesową do WARSTWY "
                 "niezależnej od widoku, bo to ona ma największą wartość i najdłużej żyje; (2) "
                 "zacząć od modułów o małym ruchu i luźnych zależnościach; (3) ujednolicić "
                 "UWierzytelnienie, SESJĘ i TOŻSAMOŚĆ oraz ruting/nagłówki, żeby oba światy "
                 "widziały tego samego użytkownika; (4) utrzymywać wspólną bazę i kontrakty, ale "
                 "oddzielić warstwę dostępu. Ryzyka, których nie da się uniknąć: PODWÓJNE "
                 "utrzymywanie w okresie przejściowym, rozjazd logiki kopiowanej do dwóch miejsc, "
                 "stan VIEWSTATE/stan widoku nieprzenośny wprost, ukryte zależności (kontrolki "
                 "trzecich firm, komponenty) oraz spadek morale zespołu przy długim projekcie bez "
                 "widocznych efektów. Dlatego kluczowe są TESTY REGRESJI i ZACHOWANIA (pomiar, że "
                 "nowy fragment działa jak stary), kolejność według ryzyka i widoczne kamienie "
                 "milowe."
             ),
             expect="Migracja inkrementalna z współistnieniem, wydzielenie logiki, wspólna tożsamość, testy regresji; ryzyko podwójnego utrzymania.")
]


def fill() -> None:
    register(_T)
