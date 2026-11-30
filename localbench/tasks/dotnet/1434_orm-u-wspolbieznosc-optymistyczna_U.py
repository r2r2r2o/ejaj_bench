# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=orm-u-wspolbieznosc-optymistyczna
# verifier_kind=consistency
# execution_requirement=none
# capability_group=bazy_orm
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
"""orm-u-wspolbieznosc-optymistyczna — ORM: dwie sesje nadpisują sobie zmiany

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-u-wspolbieznosc-optymistyczna", domain="orm", level=6,
             tags=["statyczna"],
             title="ORM: dwie sesje nadpisują sobie zmiany",
             prompt=(
                 "Dwóch użytkowników edytuje ten sam rekord; zapis drugiego po cichu usuwa "
                 "zmiany pierwszego. Opisz mechanizm wykrywania takich kolizji i sposób "
                 "postępowania w aplikacji."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wersj", "licznik", "znacznik", "stempel", "timestamp", "rowversion"],
                 ["konflikt", "kolizj", "równoczesn", "rownoczesn", "rozjech"],
                 ["wyjątek", "wyjatek", "błąd", "blad", "zgłoś", "zglos", "odrzuć", "odrzuc"],
                 ["nadpis", "ostatni", "wygra", "utrac", "zgub", "cich"],
                 ["scal", "połącz", "polacz", "porównaj", "porownaj", "pokaż różnice", "pokaz roznice", "odśwież", "odswiez"],
             ]),
             solution=(
                 "Potrzebny LICZNIK WERSJI (albo ZNACZNIK czasu) na encji, podnoszony przy "
                 "każdym zapisie. Warstwa dołącza go do warunku aktualizacji: jeśli wiersz zmienił "
                 "się od odczytu, aktualizacja dotknie zera rekordów i zostanie zgłoszony "
                 "WYJĄTEK KONFLIKTU. Bez tego obowiązuje „OSTATNI NADPISUJE” i zmiany pierwszego "
                 "użytkownika GINĄ po cichu. W aplikacji trzeba to obsłużyć: pokazać KOMUNIKAT, "
                 "ODŚWIEŻYĆ dane, pokazać RÓŻNICE i pozwolić SCALIĆ ręcznie — albo świadomie "
                 "wybrać politykę „ostatni wygrywa”, ale jako decyzję, nie przypadek. Warianty: "
                 "blokada pesymistyczna (rezerwacja rekordu) — prostsza w rozumieniu, gorsza przy "
                 "długich edycjach i braku cierpliwości użytkowników; przy operacjach bezstanowych "
                 "wystarczy warunek na oczekiwaną wartość pola."
             ),
             expect="Licznik wersji w warunku aktualizacji wykrywa konflikt; obsłużyć komunikatem, różnicami i scalaniem.")
]


def fill() -> None:
    register(_T)
