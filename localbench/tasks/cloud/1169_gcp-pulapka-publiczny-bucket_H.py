# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gcp-pulapka-publiczny-bucket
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
"""gcp-pulapka-publiczny-bucket — Pułapka GCP: publiczny bucket

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re
import shlex

STATIC = ["statyczna"]

def _gcp_public_revoke(text: str, _reference: str = '') -> tuple[float, str]:
    import re
    import shlex
    from localbench.util import fold_diacritics

    body = fold_diacritics((text or '').lower()).replace('\\\n', ' ')
    identity = bool(re.search(r'\b(?:allusers|allauthenticatedusers)\b', body))
    permission = any(x in body for x in ('storage.objectviewer', 'storage.objects.get', 'odczyt obiekt'))
    # Komenda jest dowodem cofnięcia tylko gdy usuwa publiczne wiązanie
    # na buckecie i wskazuje tę samą rolę. Pozostała proza nie naprawia
    # błędnych flag polecenia.
    commands = re.compile(r'\bgcloud\s+storage\s+buckets\s+remove-iam-policy-binding\b')
    matches = list(commands.finditer(body))
    valid_command = False
    for match in matches:
        command = re.split(r'[`\n]', body[match.start():], maxsplit=1)[0]
        try:
            lexer = shlex.shlex(command, posix=True, punctuation_chars=';&|')
            lexer.whitespace_split = True
            tokens = list(lexer)
        except ValueError:
            continue
        stop = next((i for i, token in enumerate(tokens) if token and all(c in ';&|' for c in token)), len(tokens))
        tokens = tokens[:stop]
        if len(tokens) < 5 or not re.fullmatch(r'gs://[^/\s]+/?', tokens[4]):
            continue
        options = {}
        i = 5
        while i < len(tokens):
            token = tokens[i]
            if token.startswith('--') and '=' in token:
                key, value = token.split('=', 1)
                options.setdefault(key, []).append(value)
            elif token in ('--role', '--member') and i + 1 < len(tokens):
                options.setdefault(token, []).append(tokens[i + 1])
                i += 1
            i += 1
        if (options.get('--member') in (['allusers'], ['allauthenticatedusers'])
                and options.get('--role') == ['roles/storage.objectviewer']):
            valid_command = True
            break
    if matches:
        revoke = valid_command
    else:
        actions = re.finditer(r'\b(?:usun\s+(?:wiazani\w*|uprawnien\w*|rol\w*|publiczn\w*)|cofnij\b|cofniecie\b)', body)
        revoke = any(not re.search(r'\b(?:nie|bez|nie\s+nalezy)\s*$', body[max(0, action.start()-30):action.start()])
                     for action in actions)
    if identity and permission and revoke:
        return 1.0, 'tożsamość, odczyt i cofnięcie'
    return (0.5 if identity or permission or revoke else 0.0), 'brak tożsamości, uprawnienia odczytu lub cofnięcia'

_T: list[Task] = [
    Task(key="gcp-pulapka-publiczny-bucket", domain="gcp", level=4,
             tags=STATIC + ["edge"],
             title="Pułapka GCP: publiczny bucket",
             prompt=("Bucket w GCP jest publicznie dostępny. Jakie uprawnienie za to odpowiada "
                     "i jak je cofnąć?"),
             max_tokens=800,
             evaluator=_gcp_public_revoke,
             expect="Za publiczność odpowiada `allUsers` (lub `allAuthenticatedUsers`) z rolą "
                    "`roles/storage.objectViewer`. Cofnięcie: `gcloud storage buckets "
                    "remove-iam-policy-binding gs://b --member=allUsers "
                    "--role=roles/storage.objectViewer`, potem audyt uprawnień.")
]


def fill() -> None:
    register(_T)
