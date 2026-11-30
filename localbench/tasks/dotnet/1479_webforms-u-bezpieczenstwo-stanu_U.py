# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=webforms-u-bezpieczenstwo-stanu
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""webforms-u-bezpieczenstwo-stanu — WebForms: stan przeglądany z zewnątrz i podmieniane dane formularza

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-u-bezpieczenstwo-stanu", domain="webforms", level=6,
             tags=["statyczna"],
             title="WebForms: stan przeglądany z zewnątrz i podmieniane dane formularza",
             prompt=(
                 "Ktoś z zewnątrz potrafi odczytać zawartość ukrytych pól strony i podmienić "
                 "wartości wysyłane do serwera. Opisz, co trzeba zabezpieczyć i jak to zrobić "
                 "systemowo."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["podpis", "sygnatur", "integralnośc", "integralnos", "szyfrowan", "szyfruj"],
                 ["klucz", "maszynow", "per użytkownik", "na użytkownika", "rotacj", "przechowywan"],
                 ["nie ufa", "nie ufac", "nigdy", "walidacj", "sprawdzen", "po stronie serwera"],
                 ["uprawnie", "autoryzacj", "rol", "zakres", "polityk"],
                 ["wrażliw", "wrazliw", "tajn", "sekret", "danych osobow", "identyfikator"],
             ]),
             solution=(
                 "Ukryte pola nie są tajne — wszystko, co wysyłasz do przeglądarki, użytkownik "
                 "widzi i może zmienić. Zabezpieczenia: (1) PODPIS (sygnatura integralności, "
                 "opcjonalnie SZYFROWANIE) stanu, z KLUCZEM trzymanym po stronie serwera, "
                 "najlepiej PER UŻYTKOWNIK/MASZYNĘ z ROTACJĄ, żeby nie dało się podmienić ani "
                 "odtworzyć z innej sesji; (2) ZASADA: NIGDY NIE UFAĆ danym z przeglądarki — "
                 "każda wartość podlega WALIDACJI i weryfikacji PO STRONY SERWERA, także "
                 "identyfikatory rekordów (nie wierzyć, że klient przysłał swój); (3) "
                 "AUTORYZACJA na każdą OPERACJĘ i ZAKRES danych, bo pole może być poprawne, a "
                 "uprawnienia nie; (4) nie umieszczać w stanie WRAŻLIWYCH/Tajnych danych "
                 "(SEKRETY, DANE OSOBOWE), tylko IDENTYFIKATOR i odtworzenie z magazynu. "
                 "Systemowo: jedno miejsce podpisuje i weryfikuje stan, wspólna walidacja, testy "
                 "penetracyjne i przegląd, oraz świadomość, że każda nowa kontrolka dziedziczy "
                 "te reguły."
             ),
             expect="Podpisywanie/szyfrowanie stanu z kluczem per użytkownik, walidacja i autoryzacja serwerowa, brak danych wrażliwych w polach.")
]


def fill() -> None:
    register(_T)
