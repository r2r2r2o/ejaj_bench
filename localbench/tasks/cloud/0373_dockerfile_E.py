# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dockerfile
# verifier_kind=consistency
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
"""dockerfile — Dockerfile: wieloetapowy build

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _dockerfile(text: str) -> tuple[float, str]:
    """Sprawdza etapy oraz instrukcje obrazu końcowego, bez budowania obrazu."""
    from localbench.util import extract_code

    body = extract_code(text, ("dockerfile",)) or text
    body = re.sub(r"\\[ \t]*\r?\n", " ", body)
    stages: list[tuple[str, str | None, list[tuple[str, str]]]] = []
    for instruction, args in re.findall(r"(?m)^[ \t]*([A-Za-z]+)[ \t]+([^\r\n]+)", body):
        instruction = instruction.upper()
        if instruction == "FROM":
            match = re.fullmatch(r"(?:--platform=\S+\s+)?(\S+)(?:\s+AS\s+([\w.-]+))?\s*", args, re.I)
            if not match:
                return 0.0, "niepoprawna instrukcja FROM"
            stages.append((match[1], match[2].lower() if match[2] else None, []))
        elif stages:
            stages[-1][2].append((instruction, args.strip()))
    if not stages:
        return 0.0, "brak etapów FROM"

    image, _, runtime = stages[-1]
    builders = {str(i) for i, (_, _, code) in enumerate(stages[:-1])
                if any(op == "RUN" and re.search(r"\b(?:pip3?\s+install|uv\s+(?:pip\s+install|sync)|poetry\s+install)\b", arg)
                       for op, arg in code)}
    aliases = {alias: str(i) for i, (_, alias, _) in enumerate(stages[:-1]) if alias is not None}
    copy_sources = [m[1].lower() for op, arg in runtime if op == "COPY"
                    for m in re.finditer(r"(?:^|\s)--from=(\S+)", arg)]
    users = [arg.split()[0].split(":")[0].lower() for op, arg in runtime if op == "USER"]
    health = [arg for op, arg in runtime if op == "HEALTHCHECK"]
    checks = {
        "instalacja w etapie build": bool(builders),
        "runtime python:3.12-slim": image.removeprefix("docker.io/library/").split("@")[0] == "python:3.12-slim",
        "COPY --from wskazuje etap build": any(aliases.get(src, src) in builders for src in copy_sources)
            and all(not src.isdecimal() or int(src) < len(stages) - 1 for src in copy_sources),
        "użytkownik końcowy nie-root": bool(users) and users[-1] not in {"root", "0"},
        "HEALTHCHECK": bool(health) and health[-1].upper() != "NONE",
        "EXPOSE 8000": any(op == "EXPOSE" and any(p in {"8000", "8000/tcp"} for p in arg.split())
                          for op, arg in runtime),
    }
    return _required_checks(checks)

def _required_checks(checks: dict[str, bool]) -> tuple[float, str]:
    missing = [name for name, met in checks.items() if not met]
    if not missing:
        return 1.0, "ok"
    return min(sum(checks.values()) / len(checks), 0.5), "brak: " + ", ".join(missing)

_T: list[Task] = [
    Task(
        key="dockerfile", domain="terraform", level=2, lang="pl", tags=["docker"],
        title="Dockerfile: wieloetapowy build",
        prompt=(
            "Napisz wieloetapowy Dockerfile dla aplikacji Python (FastAPI): etap build z instalacją zależności, "
            "etap runtime na `python:3.12-slim`, użytkownik nie-root, `HEALTHCHECK`, port 8000.\n"
            "Zwróć tylko Dockerfile w ```dockerfile."
        ),
        max_tokens=900, kind="text",
        evaluator=lambda text, _r="": _dockerfile(text),
        solution="""
FROM python:3.12 AS build
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-slim
WORKDIR /app
COPY --from=build /install /usr/local
COPY . .
RUN useradd -m appuser
USER appuser
EXPOSE 8000
HEALTHCHECK CMD python -c "import urllib.request;urllib.request.urlopen('http://localhost:8000/health')" || exit 1
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
""",
        expect="FROM python:3.12 AS build\nWORKDIR /app\nCOPY requirements.txt .\nRUN pip install --prefix=/install -r requirements.txt\n\nFROM python:3.12-slim\nWORKDIR /app\nCOPY --from=build /install /usr/local\nCOPY . .\nRUN useradd -m appuser\nUSER appuser\nHEALTHCHECK CMD python -c \"import urllib.request;urllib.request.urlopen(\'http://localhost:8000/health\')\" || exit 1\nEXPOSE 8000\nCMD [\"uvicorn\", \"app.main:app\", \"--host\", \"0.0.0.0\", \"--port\", \"8000\"]",
    )
]


def fill() -> None:
    register(_T)
