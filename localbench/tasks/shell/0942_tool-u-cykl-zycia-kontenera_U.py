# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tool-u-cykl-zycia-kontenera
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
"""tool-u-cykl-zycia-kontenera — Narzędzia: kontener kończy pracę zaraz po starcie

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="tool-u-cykl-zycia-kontenera", domain="narzedzia", level=6,
             title="Narzędzia: kontener kończy pracę zaraz po starcie",
             prompt=(
                 "Kontener z aplikacją zatrzymuje się po sekundzie z kodem zero, choć na maszynie "
                 "ten sam program działa dalej. Wyjaśnij i popraw."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["pid 1", "proces główn", "entrypoint", "cmd"],
                 ["tło", "daemon", "w tle", "fork"],
                 ["pierwszym planie", "foreground", "nie odłącza"],
                 ["sygnał", "sigterm", "przekazywan", "obsług"],
                 ["log", "dziennik", "śledź", "śledzeni"],
             ]),
             solution=(
                 "Kontener żyje tak długo, jak jego PROCES GŁÓWNY (PID 1). Jeśli polecenie startowe "
                 "uruchamia program W TLE (daemon) albo skrypt kończy się po starcie usługi, "
                 "proces główny wychodzi i kontener gaśnie. Poprawka: uruchamiać proces PIERWSZYM "
                 "PLANIE, bez odłączania, albo użyć NADZORCY/init-a, który zostaje na czele. Druga "
                 "sprawa to SYGNAŁY: proces główny musi je PRZEJMOWAĆ i przekazywać, inaczej "
                 "zatrzymanie kończy się twardym ubicem bez porządnego zamknięcia. Trzecia: LOGI "
                 "muszą iść na wyjście standardowe, bo inaczej ich nie widać; przy wielu procesach "
                 "potrzebny jest wspólny strumień."
             ),
             expect="""PID 1 = proces główny w foreground; sygnały i logi na stdout.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: tło, daemon, w tle, fork.""")
]


def fill() -> None:
    register(_T)
