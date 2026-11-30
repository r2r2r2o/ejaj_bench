# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gcp-gcloud-upload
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""gcp-gcloud-upload — GCP: wysłanie pliku do Cloud Storage

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re
import shlex

STATIC = ["statyczna"]

def _gcp_storage_upload(text: str, _reference: str = '') -> tuple[float, str]:
    """Rozpoznaje typowe polecenia uploadu i uprawnienie; nie uruchamia CLI."""
    import re
    import shlex
    from localbench.util import fold_diacritics

    body = fold_diacritics((text or '').lower()).replace('\\\n', ' ')
    # Białe listy opcji ułatwiają oddzielenie ich wartości od źródła/celu.
    # Nieznana opcja bez '=' daje niejednoznaczny wynik, nie udajemy parsera CLI.
    boolean_flags = {'--recursive', '-r', '-R', '--no-clobber', '-n', '--quiet', '-q',
                     '--continue-on-error', '-c', '--all-versions', '--print-created-message', '-v'}
    boolean_flags = {flag.lower() for flag in boolean_flags}
    value_flags = {'--project', '--impersonate-service-account', '--account', '--billing-project',
                   '--content-type', '--content-language', '--content-encoding', '--cache-control',
                   '--content-disposition', '--custom-metadata', '--storage-class', '--manifest-path',
                   '--if-generation-match', '--verbosity', '--format'}
    cmd = False
    for match in re.finditer(r'\bgcloud\s+storage\s+cp\b', body):
        raw = re.split(r'[`\n]', body[match.start():], maxsplit=1)[0]
        try:
            lexer = shlex.shlex(raw, posix=True, punctuation_chars=';&|')
            lexer.whitespace_split = True
            tokens = list(lexer)
        except ValueError:
            continue
        stop = next((i for i, token in enumerate(tokens) if token and all(c in ';&|' for c in token)), len(tokens))
        tokens = tokens[:stop]
        args, i, options_end, malformed = [], 3, False, False
        while i < len(tokens):
            token = tokens[i]
            if token == '--' and not options_end:
                options_end = True
            elif not options_end and token.startswith('-') and token != '-':
                key, eq, value = token.partition('=')
                if eq:
                    if key not in value_flags or not value:
                        malformed = True
                        break
                elif key in value_flags:
                    if i + 1 >= len(tokens) or tokens[i + 1].startswith('-'):
                        malformed = True
                        break
                    i += 1
                elif key not in boolean_flags:
                    malformed = True
                    break
            else:
                args.append(token)
            i += 1
        if (not malformed and len(args) >= 2
                and re.fullmatch(r'gs://[^/\s]+(?:/[^\s]*)?', args[-1])
                and all(not re.match(r'(?!file://)[a-z][a-z0-9+.-]*://', arg) for arg in args[:-1])):
            cmd = True
            break
    permission = False
    for match in re.finditer(r'(?<![\w.])(?:roles/)?storage\.(?:objects\.create|objectcreator|objectadmin|admin)\b', body):
        before = body[max(0, match.start()-30):match.start()]
        after = body[match.end():match.end()+40]
        if (not re.search(r'\b(?:nie|bez|not|without|nie\s+(?:jest|sa)\s+(?:potrzebn\w*|wymagan\w*))\s*$', before)
                and not re.match(r'\s+(?:nie\s+(?:jest|sa)\s+(?:wymagan|potrzebn)|is\s+not\s+required)', after)):
            permission = True
            break
    if cmd and permission:
        return 1.0, 'polecenie uploadu i uprawnienie tworzenia obiektu'
    return (0.5 if cmd or permission else 0.0), 'wymagane polecenie uploadu gcloud i uprawnienie tworzenia obiektu'

_T: list[Task] = [
    Task(key="gcp-gcloud-upload", domain="gcp", level=2, tags=STATIC,
             title="GCP: wysłanie pliku do Cloud Storage",
             prompt=("Jakim poleceniem `gcloud` wysłać plik do bucketa Cloud Storage? Podaj "
                     "polecenie i wyjaśnij wymagane uprawnienie."),
             max_tokens=900,
             evaluator=_gcp_storage_upload,
             expect="`gcloud storage cp plik.txt gs://moj-bucket/` (dawniej `gsutil cp`). "
                    "Wymaga roli np. `roles/storage.objectCreator` (lub wyższej) na buckecie.")
]


def fill() -> None:
    register(_T)
