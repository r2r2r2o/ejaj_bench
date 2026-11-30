# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=postgres-v-read-committed-i-niepowtarzalny-odczyt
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
"""postgres-v-read-committed-i-niepowtarzalny-odczyt — PostgreSQL: ten sam SELECT dwa razy daje różne sumy (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="postgres-v-read-committed-i-niepowtarzalny-odczyt", domain="postgres",
             level=5,
             title="PostgreSQL: ten sam SELECT dwa razy daje różne sumy (V)",
             prompt=(
                 "Transakcja czyta sumę sald, potem coś liczy przez kilka sekund i czyta sumę "
                 "ponownie — wynik jest inny. Poziom izolacji to READ COMMITTED (domyślny), "
                 "a aplikacja nie robi żadnych zapisów. Zespół twierdzi, że „transakcja powinna "
                 "widzieć spójny stan”. Wyjaśnij, co gwarantuje ten poziom i co zrobić, "
                 "żeby sumy były zgodne."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["zatwierdzon", "zatwierdzon", "commit", "zacommitowan"],
                 ["każde polecenie", "kazde polecenie", "każdego polecenia", "kazdego polecenia",
                  "statement", "nowy snapshot", "nową migawk", "nowa migawk"],
                 ["repeatable read", "powtarzaln", "snapshot", "migawk", "serializable"],
                 ["niepowtarzaln", "niepowtarzaln", "phantom", "fant"],
                 ["blokad", "lock", "for share", "emulacj", "poziom izolacji"],
             ]),
             solution=(
                 "READ COMMITTED pokazuje zatwierdzone dane z nowej migawki dla każdego "
                 "polecenia. Zatwierdzone zmiany między SELECT-ami mogą powodować "
                 "niepowtarzalny odczyt i fantomy. REPEATABLE READ zapewnia transakcji "
                 "stały snapshot, więc w tym scenariuszu dwie sumy są zgodne; przy "
                 "SERIALIZABLE należy być gotowym ponowić transakcję po błędzie. "
                 "Inną możliwością jest jedno zapytanie albo odpowiednia blokada tabeli "
                 "SHARE przed pierwszym odczytem, kosztem współbieżności. Same blokady "
                 "wierszy SELECT FOR SHARE nie chronią przed nowymi wierszami i nie "
                 "zapewniają stałej sumy bez dodatkowych założeń."
             ),
             expect="""READ COMMITTED daje nowy snapshot na każde polecenie; stały snapshot zapewnia REPEATABLE READ. Blokady wierszy nie wykluczają nowych wierszy.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: niepowtarzaln, niepowtarzaln, phantom, fant.""")
]


def fill() -> None:
    register(_T)
