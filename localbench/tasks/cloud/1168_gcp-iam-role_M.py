# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gcp-iam-role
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
"""gcp-iam-role — GCP: IAM i zasada least privilege

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re
import shlex

STATIC = ["statyczna"]

def _gcp_bucket_iam(text: str, _reference: str = '') -> tuple[float, str]:
    """Wiąże bucket, użytkownika i rolę z tym samym poleceniem (nie wykonuje CLI)."""
    import re
    import shlex
    body = (text or '').replace('\\\n', ' ')
    for line in body.splitlines():
        match = re.search(r'\bgcloud\s+storage\s+buckets\s+add-iam-policy-binding\b', line, re.I)
        if not match:
            continue
        try:
            command = line[match.start():].split('`', 1)[0]
            lexer = shlex.shlex(command, posix=True, punctuation_chars=';&|')
            lexer.whitespace_split = True
            tokens = list(lexer)
        except ValueError:
            continue
        stop = next((i for i, t in enumerate(tokens) if t and all(c in ';&|' for c in t)), len(tokens))
        tokens = tokens[:stop]
        if len(tokens) < 5 or not re.fullmatch(r'gs://[^/\s]+/?', tokens[4], re.I):
            continue
        opts = {}
        i = 5
        while i < len(tokens):
            t = tokens[i]
            if t.startswith('--') and '=' in t:
                key, value = t.split('=', 1)
                opts.setdefault(key.lower(), []).append(value)
            elif t.lower() in ('--role', '--member') and i + 1 < len(tokens):
                opts.setdefault(t.lower(), []).append(tokens[i + 1])
                i += 1
            i += 1
        role = opts.get('--role', [])
        member = opts.get('--member', [])
        if (len(role) == len(member) == 1 and role[0].lower() == 'roles/storage.objectviewer'
                and re.fullmatch(r'user:[^\s:]+', member[0], re.I)):
            return 1.0, 'wiązanie roli Object Viewer dla użytkownika na buckecie'
    return 0.0, 'wymagane bucketowe wiązanie gcloud z użytkownikiem i rolą Object Viewer w tym samym poleceniu'

_T: list[Task] = [
    Task(key="gcp-iam-role", domain="gcp", level=3, tags=STATIC,
             title="GCP: IAM i zasada least privilege",
             prompt=("Jak w GCP nadać użytkownikowi dostęp tylko do odczytu obiektów w jednym "
                     "buckecie? Podaj rolę i polecenie `gcloud`."),
             max_tokens=900,
             evaluator=_gcp_bucket_iam,
             expect="Rola `roles/storage.objectViewer` na poziomie bucketu: "
                    "`gcloud storage buckets add-iam-policy-binding gs://bucket "
                    "--member=user:x@y --role=roles/storage.objectViewer`. "
                    "Wiązanie na buckecie, nie na projekcie — zasada least privilege.")
]


def fill() -> None:
    register(_T)
