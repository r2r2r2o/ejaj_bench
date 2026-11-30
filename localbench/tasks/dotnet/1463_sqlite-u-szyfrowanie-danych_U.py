# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=sqlite-u-szyfrowanie-danych
# verifier_kind=rubric_judge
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
"""sqlite-u-szyfrowanie-danych — SQLite: wrażliwe dane w pliku na dysku użytkownika

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="sqlite-u-szyfrowanie-danych", domain="sqlite", level=6,
             title="SQLite: wrażliwe dane w pliku na dysku użytkownika",
             prompt=(
                 "Aplikacja desktopowa trzyma wrażliwe informacje w pliku na dysku użytkownika. "
                 "Opisz, jak ograniczyć skutki przejęcia komputera, i wskaż słaby punkt takich "
                 "zabezpieczeń."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["szyfrowan", "szyfruj", "zaszyfrow", "szyfr"],
                 ["klucz", "hasło", "haslo", "sekret", "przechowywan"],
                 ["pamięć", "pamiec", "proces", "połączen", "tymczasow", "swap", "zrzut"],
                 ["kopia", "backup", "przenośn", "przenosn", "utrat", "urządzen", "urzadzen"],
                 ["uprawnie", "dostęp", "dostep", "rol", "system", "użytkownik", "uzytkownik", "profil"],
             ]),
             solution=(
                 "Plik trzeba ZASZYFROWAĆ (szyfrowanie całej bazy rozszerzeniem silnika albo "
                 "warstwą plikową), a nie tylko ukryć. KLUCZ nie może leżeć obok bazy w "
                 "konfiguracji: powinien być wyprowadzony z HASŁA użytkownika przez funkcję "
                 "wolno działającą (KDF) albo trzymany w magazynie SEKRETÓW systemu, z ochroną "
                 "sprzętową, jeśli dostępna. Co jeszcze: dane trafiają do PAMIĘCI PROCESU i do "
                 "pliku TYMCZASOWEGO/SWAP — szyfrowanie pliku bazy tego nie obejmuje, więc "
                 "trzeba ograniczyć zrzuty i czyścić pliki tymczasowe. KOPIE: zaszyfrowane i z "
                 "osobno chronionym kluczem, bo nieszyfrowana kopia obchodzi całą ochronę. "
                 "UPRAWNIENIA: minimalne prawa do pliku i katalogu, osobny UŻYTKOWNIK/PROFIL, "
                 "brak danych wrażliwych w logach. Słaby punkt: przy przejęciu komputera z "
                 "uruchomioną aplikacją klucz jest w pamięci, a użytkownik ma dostęp — szyfrowanie "
                 "chroni przed kradzieżą nośnika, nie przed żywym atakiem; do tego dochodzi "
                 "URZĄDZENIE bez blokady ekranu i możliwość UTRATY klucza wraz z danymi."
             ),
             expect="""Szyfrowanie bazy, klucz z hasła/KDF lub magazynu sekretów, ochrona pamięci i kopii, uprawnienia; słabość to aktywna sesja.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kopia, backup, przenośn, przenosn, utrat, urządzen, urzadzen.""")
]


def fill() -> None:
    register(_T)
