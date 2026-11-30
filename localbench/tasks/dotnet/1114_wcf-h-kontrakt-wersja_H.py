# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wcf-h-kontrakt-wersja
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
"""wcf-h-kontrakt-wersja — WCF: dodanie metody do interfejsu zepsuło starych klientów

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wcf-h-kontrakt-wersja", domain="wcf", level=4,
             tags=["edge", "statyczna"],
             title="WCF: dodanie metody do interfejsu zepsuło starych klientów",
             prompt=(
                 "Po dołożeniu jednej metody do serwisu część aplikacji przestała się poprawnie "
                 "łączyć, choć nie woła tej metody. Wyjaśnij, dlaczego taka zmiana może psuć "
                 "współpracę ze starymi klientami, i jak rozwijać serwis bezpiecznie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["umow", "kontrakt", "interfejs", "atrybut"],
                 ["zgodnośc", "zgodnosc", "wstecz", "kompatybiln", "niekompatybiln"],
                 ["wersj", "now", "osobn", "równolegl", "rownolegl", "nowy interfejs"],
                 ["nazw", "przestrzen", "namespace", "nazwa operacj", "opis", "wsdl"],
             ]),
             solution=(
                 "UMOWA (kontrakt) jest publicznym interfejsem, a narzędzia generują z niej opis "
                 "usługi; każda zmiana interfejsu zmienia ten opis i może zerwać ZGODNOŚĆ "
                 "WSTECZ. Dokładanie operacji bywa niekompatybilne, gdy zmienia się nazwa umowy "
                 "lub sposób jej prezentacji w opisie; jeszcze groźniejsze jest zmienianie "
                 "istniejących operacji i typów danych. Bezpieczne rozwijanie: dodawać NOWE "
                 "operacje bez ruszania starych, a zmiany niekompatybilne wprowadzać jako OSOBNĄ "
                 "WERSJĘ umowy (inna NAZWA lub PRZESTRZEŃ NAZW), utrzymywaną RÓWNOLEGLE w okresie "
                 "przejściowym. Nie zmieniać nazw operacji ani znaczenia parametrów, nie usuwać "
                 "pól bez uzgodnionego terminu. Praktyka: umowę traktować jak API — wersjonować, "
                 "testować starym klientem po każdej zmianie i pytać o telemetrię użycia, zanim "
                 "cokolwiek wyłączyć."
             ),
             expect="""Kontrakt to publiczny interfejs; nowa operacja może zmienić opis — nowa umowa/namespace i wersjonowanie równoległe.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zgodnośc, zgodnosc, wstecz, kompatybiln, niekompatybiln.""")
]


def fill() -> None:
    register(_T)
