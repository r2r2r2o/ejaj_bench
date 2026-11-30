# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bledy-u-usuniecie-cache-pogarsza
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""bledy-u-usuniecie-cache-pogarsza — Błędy: „zbędny” cache wyłączony i serwer pada (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bledy-u-usuniecie-cache-pogarsza", domain="bledy",
             level=6,
             title="Błędy: „zbędny” cache wyłączony i serwer pada (U)",
             prompt=(
                 "Aby uprościć system, zespół wyłączył warstwę cache’u, uznając ją za zbędne "
                 "optymalizacje. Natychmiast po wdrożeniu baza osiągnęła 100% CPU, a czasy "
                 "odpowiedzi wzrosły stukrotnie. Na środowisku testowym wszystko działało. "
                 "Wyjaśnij oba zjawiska i podaj, jak należało to sprawdzić."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["cache", "pamięci podręcznej", "pamieci podrecznej", "bufor"],
                 ["chroni", "osłon", "oslon", "odbiorc", "odciąż", "filtr", "absor"],
                 ["trafien", "trafien", "hit", "współczynnik", "wspolczynnik"],
                 ["ruch", "obciążeni", "obciazeni", "skala", "wolumen", "produkcyjn"],
                 ["profil", "obserwowaln", "metryk", "monitorow", "eksperyment", "kanarkow",
                  "kanark"],
             ]),
             solution=(
                 "Dwa zjawiska naraz. (1) Cache nie był „zbędną optymalizacją”, tylko "
                 "OSŁONĄ bazy: przy wysokim WSPÓŁCZYNNIKU TRAFIEŃ (hit rate) 95% ruchu nie "
                 "docierał do bazy wcale. Po wyłączeniu CAŁY ruch spadł na bazę naraz — stąd "
                 "100% CPU i stukrotny wzrost czasów, bo kolejka zapytań rosła szybciej niż "
                 "baza mogła je obsłużyć. (2) Środowisko testowe niczego nie wykazało, bo miało "
                 "inny WOLUMEN i inny RUCH — na małych danych każde zapytanie jest szybkie, a "
                 "baza ma zapas mocy; dopiero PRODUKCYJNA SKALA odsłania, że cache robił pracę "
                 "za bazę. Jak należało sprawdzić: (1) zmierzyć WSPÓŁCZYNNIK TRAFIEŃ i koszt "
                 "bazy przy zerowym cache — to nie jest „zbędne”, jeśli chroni przed "
                 "przeciążeniem; (2) przeprowadzić eksperyment na PRODUKCJI w małej skali: "
                 "wyłączyć cache dla 1% ruchu (kanarkowe/eksperyment A/B) i porównać obciążenie "
                 "bazy; (3) zrobić test obciążeniowy w skali zbliżonej do produkcji; (4) "
                 "patrzeć na OBSERWOWALNOŚĆ i METRYKI przed i po, a nie na „działa lokalnie”. "
                 "Reguła: w systemach z pamięcią podręczną nie mierzy się „czy działa”, tylko "
                 "„ile ruchu dociera do źródła”; usuwanie warstwy, która chroni zasób o "
                 "skończonej przepustowości, zawsze kończy się przeciążeniem."
             ),
             expect="Cache chronił bazę (95% trafień); testy miały inny wolumen. Potrzebny "
                    "eksperyment kanarkowy, profil obciążenia i metryki trafień.")
]


def fill() -> None:
    register(_T)
