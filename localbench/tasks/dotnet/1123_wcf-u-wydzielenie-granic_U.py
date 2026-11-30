# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wcf-u-wydzielenie-granic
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
"""wcf-u-wydzielenie-granic — WCF: jedna usługa obsługuje wszystko i nie da się jej rozwijać

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wcf-u-wydzielenie-granic", domain="wcf", level=6,
             tags=["statyczna"],
             title="WCF: jedna usługa obsługuje wszystko i nie da się jej rozwijać",
             prompt=(
                 "Jedna duża usługa obsługuje zamówienia, klientów i płatności; każda zmiana "
                 "wymaga wdrożenia całości, a zespół boi się cokolwiek ruszać. Zaplanuj, jak rozbić "
                 "tę całość, co zrobić ze wspólnym składowaniem danych, od czego zacząć, w jakiej "
                 "sekwencji działać i jak później sprawdzić, że to pomogło."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["granic", "podział", "podziel", "wydziel", "rozdziel", "moduł", "modul"],
                 ["umow", "kontrakt", "interfejs", "opis", "api"],
                 ["baz", "schemat", "tabel", "własnośc", "wlasnosc", "rozdziel", "przechowywan"],
                 ["najpierw", "kolejnośc", "kolejnosc", "etap", "stopniow", "po kolei", "z kolei"],
                 ["monitor", "telemetr", "metryk", "logi", "obserwowaln", "mierzon", "pomiar"],
             ]),
             solution=(
                 "Najpierw USTALIĆ GRANICE odpowiedzialności (moduły wokół zdolności biznesowych), "
                 "a nie dzielić po technicznym podobieństwie. Kolejność: (1) wydzielić moduły w "
                 "kodzie bez zmiany wdrożenia — to najtańszy krok i od razu poprawia zrozumienie; "
                 "(2) ustalić UMOWY między modułami (KONTRAKT/INTERFEJS), żeby zależały od "
                 "zachowania, nie od wnętrza; (3) rozdzielić DANE — każdy moduł właścicielem "
                 "swojego SCHEMATU; WSPÓŁDZIELONA baza i TABELE to główna przeszkoda, więc "
                 "trzeba ją rozplątać etapami; (4) dopiero potem wydzielić osobne usługi, "
                 "zaczynając od najmniej ryzykownej i najlepiej zrozumiałej; (5) dodać MONITORING, "
                 "TELEMETRIĘ i pomiar przed i po, bo bez OBSERWOWALNOŚCI nie da się ocenić, czy "
                 "podział pomógł. Ryzyka: rozproszenie zamiast podziału (wiele usług bez granic), "
                 "przejściowe podwójne zapisy do danych, wzrost liczby wywołań sieciowych i "
                 "trudniejsze transakcje. Zasada: podział ma sens, gdy zmniejsza sprzężenie — jeśli "
                 "go nie zmniejsza, dodaje tylko koszt."
             ),
             expect="""Granice wokół zdolności biznesowych, umowy, rozdział danych; kolejność od modułów w kodzie, monitoring i pomiar.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: baz, schemat, tabel, własnośc, wlasnosc, rozdziel, przechowywan.""")
]


def fill() -> None:
    register(_T)
