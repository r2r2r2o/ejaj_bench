# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-streszczenie
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1000,"typ":"string","wynik_pole":"wynik"}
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
"""pl-streszczenie — Streszczenie ze ścisłym limitem

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _eval_summary(text: str) -> tuple[float, str]:
    words = re.findall(r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż0-9]+", text or "")
    n = len(words)
    body = (text or "").lower()
    has_city = "białymstok" in body or "bialymstok" in body
    has_topic = "czyst" in body and ("transport" in body or "stref" in body)
    if n > 20:
        return 0.0, f"{n} słów (limit 20)"
    if n == 0:
        return 0.0, "pusta odpowiedź"
    return (0.5 * has_city + 0.5 * has_topic), f"{n} słów, miasto={has_city}, temat={has_topic}"

_T: list[Task] = [
    Task(
        key="pl-streszczenie", domain="polski", level=2,
        title="Streszczenie ze ścisłym limitem",
        prompt=(
            "Streszcz poniższy tekst w maksymalnie 20 słowach. Zwróć tylko streszczenie.\n\n"
            "„Od 1 stycznia 2027 roku w Białymstoku zacznie obowiązywać strefa czystego transportu, "
            "obejmująca ścisłe centrum miasta. Wjazd do niej będą miały wyłącznie pojazdy elektryczne, "
            "wodorowe oraz te spełniające najnowsze normy emisji spalin. Mieszkańcy będą mogli do końca "
            "2027 roku wykupić tańsze abonamenty, a przedsiębiorcy dostaną dodatkowe pół roku na "
            "dostosowanie flot. Miasto planuje też rozbudowę sieci stacji ładowania oraz buspasów.”"
        ),
        max_tokens=250,
        evaluator=lambda text, _r=(""): _eval_summary(text),
        expect="Od 2027 r. w Białymstoku strefa czystego transportu ograniczy wjazd do centrum.",
    )
]


def fill() -> None:
    register(_T)
