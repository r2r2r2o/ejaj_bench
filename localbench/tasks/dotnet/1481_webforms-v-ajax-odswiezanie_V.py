"""webforms-v-ajax-odswiezanie — WebForms: częściowe odświeżanie psuje stan strony

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-v-ajax-odswiezanie", domain="webforms", difficulty=4,
             tags=["statyczna"],
             title="WebForms: częściowe odświeżanie psuje stan strony",
             prompt=(
                 "Strona odświeża tylko fragment i po kilku kliknięciach inne części przestają "
                 "reagować albo pokazują stare dane. Wyjaśnij, gdzie powstaje problem i jak "
                 "zaprojektować takie odświeżanie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["częśc", "czesc", "fragment", "obszar", "panel", "region"],
                 ["stan", "widok", "viewstate", "kontekst", "spójn", "spojn"],
                 ["serwer", "pełn", "peln", "cał", "cal", "odtworzen", "cykl", "żądan", "zadan"],
                 ["jaw", "jawn", "zależnośc", "zaleznosc", "kolejnośc", "kolejnosc", "unika", "oddziel"],
             ]),
             solution=(
                 "Odświeżanie CZĘŚCI wysyła żądanie dotyczące jednego OBSZARU, ale serwer i tak "
                 "odtwarza CAŁY cykl strony: jeśli inne fragmenty nie są odtworzone w tym żądaniu "
                 "(bo nie ma ich w drzewie albo są warunkowo pomijane), ich STAN/CZĘŚĆ WIDOKU "
                 "przestaje być spójna — stąd stare dane i martwe kontrolki. Projekt: trzymać "
                 "niezależne fragmenty jako ODDZIELNE, JAWNIE zdefiniowane REGIONY, a KONTROLKI "
                 "odtwarzać w każdym żądaniu w tej samej KOLEJNOŚCI; dane odczytywać z jednego "
                 "źródła, a nie z kopii w kilku miejscach; unikać mieszania pełnego i częściowego "
                 "odświeżania w tym samym obszarze. Wniosek: „częściowe” dotyczy tylko tego, co "
                 "wraca do przeglądarki — cykl serwerowy jest nadal CAŁY, więc STAN trzeba "
                 "projektować JAWNIE, a nie liczyć, że sam się utrzyma."
             ),
             expect="Serwer odtwarza cały cykl, więc odtwarzanie kontrolek i spójność stanu fragmentów trzeba projektować jawnie.")
]


def fill() -> None:
    register(_T)
