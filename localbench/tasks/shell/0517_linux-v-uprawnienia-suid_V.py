# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-v-uprawnienia-suid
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""linux-v-uprawnienia-suid — Linux: plik wykonywalny działa u innego użytkownika (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='linux-v-uprawnienia-suid', domain='linux',
             level=5,
             tags=[],
             title='Linux: plik wykonywalny działa u innego użytkownika (V)',
             prompt='Skrypt uruchamiany przez zwykłego użytkownika nie może zapisać do katalogu, a po zmianie uprawnień zaczyna działać — ale jego efekt jest groźniejszy, niż oczekiwano. Co się stało?',
             max_tokens=950,
             evaluator=must_have([
                 ['suid', 'setuid', 'set-uid'],
                 ['właściciel', 'wlasciciel', 'root', 'użytkownika root'],
                 ['bezpieczeństw', 'bezpieczenstw', 'ryzyk', 'podatn', 'eskalacj'],
                 ['nie używać suid', 'nie uzywac suid', 'zamiast', 'grupy', 'acl'],
             ]),
             solution='Ktoś ustawił bit SETUID (SUID): program uruchomiony przez zwykłego użytkownika działa z uprawnieniami WŁAŚCICIELA pliku — najczęściej roota. To omija kontrolę dostępu, więc skrypt może zapisać tam, gdzie wcześniej nie mógł. Koszt: ogromny wzrost RYZYKA, bo każdy błąd w skrypcie (wstrzyknięcie zmiennej, wywołanie programu z PATH) staje się drogą do ESKALACJI uprawnień. Na Linuksie bit SUID jest zwykle ignorowany dla skryptów, ale bywa włączany w łagodniejszym trybie — i wtedy jest jeszcze groźniejszy, bo wygląda na bezpieczny. Zasada: NIE UŻYWAĆ SUID do skryptów; dać użytkownikowi prawo zapisu przez grupę, ACL albo przez usługę uruchamianą przez systemd z ograniczonymi uprawnieniami.',
             expect="""Ktoś ustawił bit SETUID (SUID): program uruchomiony przez zwykłego użytkownika działa z uprawnieniami WŁAŚCICIELA pliku — najczęściej roota.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: bezpieczeństw, bezpieczenstw, ryzyk, podatn, eskalacj, nie używać suid, nie uzywac suid, zamiast, grupy, acl.""")
]


def fill() -> None:
    register(_T)
