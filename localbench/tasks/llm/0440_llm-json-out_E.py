"""llm-json-out — LLM: wymuszanie JSON-a

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re
from localbench.util import fold_diacritics

def _json_output_techniques(text: str, reference: str = '') -> tuple[float, str]:
    """Count distinct mechanisms, not names of APIs or repeated cues."""
    body = fold_diacritics((text or '').casefold()).replace('`', '').replace('**', '')
    methods = []
    for line in (line.strip() for line in body.splitlines() if line.strip()):
        json_syntax = re.search(r'\b(?:json|json_schema|gramatyk\w* formaln\w*)\b', line)
        decoding_step = re.search(r'\b(?:dekod\w*|token\w*|logit\w*|generacj\w*)\b', line)
        restricted_api = re.search(r'\b(?:gbnf|constrained decoding|structured outputs?)\b', line)
        restriction = re.search(
            r'(?<!nie )\b(?:strict|mask\w*|blok\w*|dopuszcz\w*|ogranicz\w*|wymusz\w*)\b', line,
        )
        decode = json_syntax and restriction and (decoding_step or restricted_api)
        serialize = re.search(
            r'\b(?:json\.(?:stringify|dumps)|serializ\w*[^.!?]{0,75}\bjson\b|'
            r'json\b[^.!?]{0,75}\bserializ\w*)', line,
        )
        parse = re.search(
            r'\b(?:json\.(?:parse|loads)|parser\w*|parsuj\w*|parsow\w*|walid\w*|sprawdz\w*|validat\w*)\b', line,
        ) and re.search(
            r'\b(?:json|json_schema|skladni\w*)\b', line,
        ) and re.search(
            r'\b(?:odrzuc\w*|ponow\w*|retry|fallback|awaryjn\w*|nie (?:zwrac|przekaz)\w*|'
            r'(?:tylko|wylacznie)\s+poprawn\w*|zwroc\w*\s+blad)\b', line,
        ) and not re.search(
            r'(?<!nie )\b(?:zwroc|zwracaj|przekaz)\s+(?:oryginal|surow\w*)'
            r'[^.!?]{0,50}\b(?:bled\w*|niepoprawn\w*)', line,
        )
        guide = re.search(r'\b(?:promp(?:t\w*|cie)|poleceni\w*|instrukcj\w*|few.shot)\b', line) and re.search(
            r'\bjson\b|\bjson_schema\b', line,
        ) and re.search(r'\b(?:format\w*|schemat\w*|przyklad\w*|wylacznie|tylko)\b', line)

        matched = [name for name, found in (
            ('dekodowanie', decode), ('serializacja', serialize), ('walidacja', parse), ('prompt', guide),
        ) if found]
        # Jeden wiersz może opisywać kilka etapów, ale liczy się jako jedna technika.
        methods.append(matched[0] if matched else None)

    distinct = len(set(methods) - {None})
    first_is_guard = bool(methods and methods[0] not in (None, 'prompt'))
    full = len(methods) == distinct == 3 and first_is_guard
    detail = f'techniki={methods} | na początku zabezpieczenie={first_is_guard}'
    return (1.0 if full else min(distinct / 3, 0.6)), detail

_T: list[Task] = [
    Task(key="llm-json-out", domain="llm", difficulty=2, lang="pl", title="LLM: wymuszanie JSON-a",
         prompt=("Aplikacja z modelem językowym nie może przekazać użytkownikowi niepoprawnego składniowo JSON-a. "
                 "Podaj trzy różne techniki, po jednej na linię, i krótko opisz działanie każdej. "
                 "Zacznij od techniki, która może zagwarantować, że błędny JSON nie trafi do użytkownika."),
         max_tokens=700,
         evaluator=_json_output_techniques,
         solution=("Waliduj kompletne wyjście ścisłym parserem JSON i odrzuć je przy błędzie, ewentualnie ponów generację.\n"
                   "Ogranicz dekodowanie do tokenów zgodnych z gramatyką JSON; nie wysyłaj uciętych odpowiedzi.\n"
                   "W prompcie opisz format JSON i pokaż przykład; to zwiększa szansę, ale nie gwarantuje poprawności."))
]


def fill() -> None:
    register(_T)
