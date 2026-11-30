# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bash-u-ciasteczka-bezpieczne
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
"""bash-u-ciasteczka-bezpieczne — Bash: skrypt z hasłem w ciasteczku (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bash-u-ciasteczka-bezpieczne", domain="bash", level=6, tags=["statyczna"],
             title="Bash: skrypt z hasłem w ciasteczku (ultra hard)",
             prompt=(
                 "Napisz skrypt, który pobiera dane z API z tokenem pobranym ze zmiennej "
                 "środowiskowej i nie wycieka go do logów ani do listy procesów. Wskaż pułapki."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["curl", "wget", "http"],
                 ["-h ", "--header", "authorization", "nagłówek", "naglowek"],
                 ["set +x", "xtrace", "nie loguj", "bez logowania", "maskuj", "redakcj"],
                 ["ps", "lista procesów", "lista procesow", "argumenty", "argv", "widać w ps"],
                 ["plik", "chmod", "600", "uprawnie", "netrc", "config"],
                 ["kod wyjścia", "status", "sprawdź odpowiedź", "sprawdz odpowiedz", "http_code"],
             ]),
             solution=(
                 "Token przekazywać przez nagłówek w `curl -H \"Authorization: Bearer $TOKEN\"` "
                 "(albo plik `.netrc`/config z `chmod 600`), nigdy jako argument `-u`/URL — "
                 "argumenty widać na liście procesów przez `ps` i w historii powłoki. W skrypcie "
                 "wyłączyć `xtrace` (`set +x`) albo maskować token, żeby nie trafił do logu. "
                 "Czytać sekret z pliku o uprawnieniach 600 albo ze zmiennej środowiskowej, nie "
                 "z argumentu. Na końcu sprawdzić `http_code`/kod wyjścia, bo cichy 401 daje "
                 "puste dane."
             ),
             expect="Nagłówek zamiast argumentu (ps!), set +x, plik 600, sprawdzenie http_code.")
]


def fill() -> None:
    register(_T)
