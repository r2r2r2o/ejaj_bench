# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dockerfile-multistage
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
"""dockerfile-multistage — Dockerfile: build wieloetapowy i mały obraz

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re
from localbench.static_eval import must_have

def _dockerfile_artifact(base):
    import re
    def _ev(text, reference=''):
        lines = (text or '').splitlines()
        instructions = [m for line in lines if (m := re.match(r'^\s*(FROM|COPY|RUN|USER|CMD|ENTRYPOINT)\s+(.+?)\s*$', line, re.I))]
        stages = []
        copies = []
        final_user, final_command = None, False
        for instruction in instructions:
            kind, args = instruction.group(1).lower(), instruction.group(2)
            if kind == 'from':
                alias = re.search(r'\s+as\s+([\w.-]+)\s*$', args, re.I)
                stages.append(alias.group(1).lower() if alias else None)
                copies = []  # liczy się kopia w finalnym etapie, nie poprzednim
                final_user, final_command = None, False
            elif kind == 'copy' and len(stages) >= 2:
                source = re.search(r'--from(?:=|\s+)([^\s]+)', args, re.I)
                if source:
                    name = source.group(1).lower()
                    previous = stages[:-1]
                    copies.append(name in previous or (name.isdigit() and int(name) < len(previous)))
            elif kind == 'user' and stages:
                final_user = args.strip().split()[0].split(':', 1)[0].lower()
            elif kind in ('cmd', 'entrypoint') and stages:
                final_command = True
        score, detail = base(text, reference)
        if len(stages) < 2 or not any(copies) or not final_user or final_user in ('root', '0') or not final_command:
            return min(score, .5), 'brak etapów, kopii z wcześniejszego etapu lub nierootowego USER/CMD w finalnym etapie'
        return score, detail
    _ev.requires = base.requires
    return _ev

_T: list[Task] = [
    Task(key="dockerfile-multistage", domain="docker", kind="text", level=2,
             tags=["statyczna"],
             title="Dockerfile: build wieloetapowy i mały obraz",
             prompt=("Napisz szkielet Dockerfile wieloetapowego dla aplikacji Node/Python: etap "
                     "budowania i etap uruchomienia na małym obrazie bazowym. Wyjaśnij, po co "
                     "`--from` i `USER`."),
             max_tokens=1050,
             evaluator=_dockerfile_artifact(must_have([
                 ['tylko wynik', 'tylko artefakt', 'bez toolchaina', 'bez kompilatora', 'nie ma toolchaina'],
                 ['niezmienny szablon', 'read-only', 'tylko do odczytu', 'warstwa zapisywalna'],
                 ['nie-root', 'mniejsza powierzchnia', 'mniejsze ryzyko', 'bez uprawnień roota'],
                 ['mniejszy obraz', 'mniejszy rozmiar', 'kilkaset mb', 'kilka mb', 'smuklejsz'],
             ])),
             expect="FROM node:20 AS builder\nWORKDIR /app\nCOPY package*.json ./\nRUN npm ci && npm run build\n\nFROM node:20-slim\nWORKDIR /app\nCOPY --from=builder /app/dist ./dist\nUSER node\nCMD [\"node\", \"dist/index.js\"]\n\nCOPY --from=builder bierze tylko wynik (bez toolchaina i dev-dependencji): w obrazie nie ma kompilatora. Obraz to niezmienny szablon (read-only) — uruchomiony kontener dostaje zapisywalną warstwę. `USER` node uruchamia proces jako nie-root, więc mniejsza powierzchnia ataku. Slim daje mniejszy obraz i mniejszy rozmiar całości.",
             solution='FROM node:20 AS builder\nWORKDIR /app\nCOPY package*.json ./\nRUN npm ci && npm run build\n\nFROM node:20-slim\nWORKDIR /app\nCOPY --from=builder /app/dist ./dist\nCOPY --from=builder /app/node_modules ./node_modules\nUSER node\nCMD ["node","dist/index.js"]\n\nCOPY --from bierze tylko wynik z etapu budowania: w obrazie nie ma toolchaina, a baza slim daje mniejszy obraz i mniejszy rozmiar calosci. USER node uruchamia jako nie-root, wiec mniejsza powierzchnia ataku. Obraz jest niezmienny i tylko do odczytu, a uruchomienie dokłada warstwe zapisywalna, dlatego obraz jest szablonem, a kontener to uruchomiona kopia.')
]


def fill() -> None:
    register(_T)
