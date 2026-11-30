# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=android-u-migracja-bazy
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
"""android-u-migracja-bazy — Android: migracja bazy bez utraty danych użytkownika

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-u-migracja-bazy", domain="android", level=6,
             tags=["statyczna"],
             title="Android: migracja bazy bez utraty danych użytkownika",
             prompt=(
                 "Wydajesz nową wersję z dwiema zmianami schematu bazy lokalnej. Opisz procedurę "
                 "migracji, zabezpieczenie przed utratą danych i strategię wycofania."
             ),
             max_tokens=800,
             evaluator=must_have([
                 # treść zawiera „wersję", „migrację" i „wycofanie" — punkt musi wymagać
                 # KONKRETU: numeru wersji, jawnego SQL, testu, kopii, migracji odwrotnej
                 ["numer wersji", "podniesc wersj", "podnieść wersję", "room", "version = ",
                  "sqlliteopenhelper", "onupgrade", "user_version"],
                 ["alter", "przebudow", "kopiowan", "jawny sql", "create table", "sql"],
                 ["test migracj", "migrationtest", "testach", "testy migracji", "test jednostkowy"],
                 ["kopia", "kopię", "backup", "eksport", "przed migracj", "export"],
                 ["migracja odwrotn", "migrację odwrotn", "rollback", "przywroc", "przywróć",
                  "fallback", "downgrade"],
             ]),
             solution=(
                 "Procedura: podnieść WERSJĘ bazy i dodać MIGRACJĘ z jawnym SQL (ALTER albo "
                 "PRZEBUDOWA tabeli z KOPIOWANIEM danych). Bezpieczeństwo: (1) TEST MIGRACJI w "
                 "testach — schemat po migracji musi się zgadzać z oczekiwanym; (2) KOPIA/EXPORT "
                 "bazy przed migracją, żeby móc odtworzyć dane; (3) migracje rób przyrostowo i "
                 "idempotentnie. Wycofanie: nowa migracja odwrotna (ROLLBACK) plus mechanizm "
                 "PRZYWRÓCENIA z kopii, gdy migracja padnie w połowie — transakcja nie zawsze "
                 "wystarcza przy przebudowie tabeli."
             ),
             expect="""Wersja schematu i migracje, testy migracji, kopia przed, rollback.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: numer wersji, podniesc wersj, podnieść wersję, room, version =, sqlliteopenhelper, onupgrade, user_version, alter, przebudow, kopiowan, jawny sql, create table, sql.""")
]


def fill() -> None:
    register(_T)
