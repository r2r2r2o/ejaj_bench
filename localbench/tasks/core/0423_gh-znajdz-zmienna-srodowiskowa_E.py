# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gh-znajdz-zmienna-srodowiskowa
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_python_dane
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
"""gh-znajdz-zmienna-srodowiskowa — GitHub: znajdź, jak ustawiana jest zmienna środowiskowa

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re
import os

def _gh_env_case(text: str) -> tuple[float, str]:
    body = text or ""
    endpoint = r"repos/encode/httpx/contents/httpx/_utils\.py\?ref=(?:refs/tags/)?0\.23\.3"
    command = bool(re.search(rf"(?m)^\s*gh\s+api\s+['\"]?/?{endpoint}(?=['\"\s]|$)", body))
    location = re.search(r"\bhttpx/_utils\.py\b[^\n]{0,100}\bget_logger\b|\bget_logger\b[^\n]{0,100}\bhttpx/_utils\.py\b", body)
    readout = bool(location and re.search(r"\bos\.environ\.get\(\s*['\"]HTTPX_LOG_LEVEL['\"]", body))
    setting = bool(re.search(r"\bHTTPX_LOG_LEVEL\b[^\n.!?]{0,60}\bDEBUG\b", body))
    wrong_file = bool(re.search(r"\bhttpx/_config\.py\b", body)) and not location
    score = 0.4 * command + 0.4 * readout + 0.2 * setting
    return min(score, 0.4) if wrong_file else score, f'tag i polecenie={command} | odczyt={readout} | DEBUG={setting}'

_T: list[Task] = [
    Task(
        key="gh-znajdz-zmienna-srodowiskowa", domain="programowanie", level=2, lang="pl", tags=["github"],
        title="GitHub: znajdź, jak ustawiana jest zmienna środowiskowa",
        prompt=(
            "W repozytorium `encode/httpx` sprawdź historyczne wydanie z tagu `0.23.3` (nie gałąź domyślną). "
            "Podaj: (1) polecenie `gh api contents` w formie `gh api repos/.../contents/...?ref=...`, "
            "które odczytuje właściwy plik z tego tagu, (2) plik, funkcję i linię odczytującą `HTTPX_LOG_LEVEL`, "
            "(3) jaką wartość ustawić przed importem, aby włączyć poziom DEBUG.\n"
            "Format: polecenie w bloku ```bash, odpowiedź w 2-3 zdaniach."
        ),
        max_tokens=700,
        evaluator=lambda text, _r=(""): _gh_env_case(text),
        expect="""```bash
gh api 'repos/encode/httpx/contents/httpx/_utils.py?ref=0.23.3' -H 'Accept: application/vnd.github.raw+json'
```
W `httpx/_utils.py` funkcja `get_logger` odczytuje zmienną instrukcją `log_level = os.environ.get("HTTPX_LOG_LEVEL", "").upper()`. Aby włączyć logowanie debugowe, ustaw `HTTPX_LOG_LEVEL=DEBUG` przed importem HTTPX.""", solution=(
            "```bash\n"
            "gh api 'repos/encode/httpx/contents/httpx/_utils.py?ref=0.23.3' -H 'Accept: application/vnd.github.raw+json'\n"
            "```\n"
            'W `httpx/_utils.py` funkcja `get_logger` odczytuje zmienną instrukcją '
            '`log_level = os.environ.get("HTTPX_LOG_LEVEL", "").upper()`. '
            'Aby włączyć logowanie debugowe, ustaw `HTTPX_LOG_LEVEL=DEBUG` przed importem HTTPX.'
        ),
    )
]


def fill() -> None:
    register(_T)
