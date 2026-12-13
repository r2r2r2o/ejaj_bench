# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-u-liczba-a-lancuch
# verifier_kind=rubric_judge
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""json-u-liczba-a-lancuch — JSON: walidacja odróżnia liczbę od łańcucha (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_SERVER_FAULT = re.compile(
    r'\b(?:blad|problem|usterka|wina)\w*\s+(?:jest\s+|lezy\s+|tkwi\s+)?(?:w\s+|po\s+stronie\s+)?'
    r'(?:serwer\w*|implementacj\w*|walidator\w*|walidacj\w*|kodzie serwera)'
    r'|\b(?:walidator\w*|implementacj\w*|kod\w* serwera|serwer\w*|walidacj\w*)\b[^.\n]{0,40}?'
    r'\b(?:nie honoruje|nie respektuje|nie przestrzega|nie stosuje|nie egzekwuje|niezgodn\w*|lamie|narusza'
    r'|blednie odrzuca|niepoprawnie odrzuca|niesluszn\w*|bezpodstawn\w*'
    r'|nie (?:ma prawa|powinien|powinna) (?:\w+ ){0,2}?odrzuc)'
)
_WRONG_DIAGNOSIS = re.compile(
    r'\b(?:blad|problem|wina)\w*\s+(?:jest\s+|lezy\s+|tkwi\s+)?(?:w|po\s+stronie)\s+'
    r'(?:klient\w*|kontrakc\w*|schemac\w*)'
    r'|\b(?:string\w*|lancuch\w*|cudzyslow\w*|identyfikator\w*)[^.\n]{0,30}\b(?:jest|sa)\s+niedozwolon'
    r'|\bserwer\w*\s+(?:\w+\s+)?(?:slusznie|poprawnie|prawidlowo|zasadnie|ma racje)'
    r'|\b(?:slusznie|poprawnie|prawidlowo) odrzuca|slusznie z punktu widzenia'
    r'|(?<!nie )\b(?:ma prawo|moze) odrzuc'
)
_ONE_TYPE = re.compile(r'\b(?:jeden|jednego|jednym|pojedyncz\w*|ten sam|tego samego|jednolit\w*)\s+(?:\w+\s+){0,2}?typ')
_NAMED_TYPE = re.compile(r'\b(?:string\w*|lancuch\w*|liczb\w*|number|integer)\b')
_EVERYWHERE = re.compile(
    r'\b(?:wszedzie|konsekwentn\w*|w calym|we wszystkich)\b|\bschemac\w*[^.\n]{0,80}\bserwer\w*'
)
_BOTH_TYPES = re.compile(
    r'\b(?:walidacj\w*|waliduj\w*|akceptuj\w*|akceptowa\w*|przyjmuj\w*|przyjmowa\w*|obsluz\w*|obslugiwa\w*'
    r'|obsluguj\w*|honoruj\w*)\b[^.\n]{0,40}?'
    r'\b(?:ob(?:u|a|ie|ydwu|ydwa)\s+(?:typ\w*|galez\w*|warian\w*|alternatyw\w*|postac\w*)'
    r'|zarowno\s+liczb\w*[^.\n]{0,15}\b(?:jak i|i)\s+(?:lancuch\w*|string\w*))'
)
_BAD_CONTRACT = re.compile(
    r'tylko w dokumentacji|bez zmiany kontraktu|klient\w*[^.\n]{0,40}\busuwa\w* cudzyslow'
)


def _union_contract(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    sentences = [part for part in re.split(r'[.!?\n]+', body) if part.strip()]
    diagnosis = bool(_SERVER_FAULT.search(body) and not _WRONG_DIAGNOSIS.search(body))
    single = any(
        _ONE_TYPE.search(part) and (_NAMED_TYPE.search(part) or _EVERYWHERE.search(part))
        for part in sentences
    )
    contract = bool((single or _BOTH_TYPES.search(body)) and not _BAD_CONTRACT.search(body))
    return (diagnosis + contract) / 2, (
        f'błąd w implementacji serwera: {diagnosis}; spójny kontrakt schematu i walidacji: {contract}'
    )

_T: list[Task] = [
    Task(key='json-u-liczba-a-lancuch', domain='json',
             level=6,
             tags=[],
             title='JSON: walidacja odróżnia liczbę od łańcucha (U)',
             prompt='Schemat dopuszcza pole identyfikatora jako liczbę albo łańcuch. Klient wysyła identyfikator w cudzysłowach, a serwer odrzuca go jako niepoprawny. Gdzie jest błąd i jak zaprojektować kontrakt?',
             max_tokens=1100,
             # F0485: łańcuch spełniający dozwoloną gałąź unii jest poprawny —
             # odrzuca go IMPLEMENTACJA niezgodna z własnym schematem, nie klient.
             evaluator=_union_contract,
             solution='Błąd jest w IMPLEMENTACJI serwera, nie w kliencie ani w samym pomyśle unii: schemat z alternatywą „liczba ALBO łańcuch” DOPUSZCZA obie gałęzie, więc łańcuch w cudzysłowach spełnia kontrakt i serwer NIE MA PRAWA go odrzucać — jego walidator jest NIEZGODNY z własnym schematem (akceptuje tylko LICZBY). Najpierw rozdziel trzy warstwy: schemat (co wolno), implementację (co kod robi) i reguły biznesowe (co ma sens). Poprawne rozwiązanie: wybrać JEDEN TYP w kontrakcie i trzymać się go wszędzie. Dla identyfikatorów praktyka mówi: ŁAŃCUCH, bo nie traci precyzji przy dużych wartościach i nie prowadzi zer. Wtedy walidacja jest jednoznaczna, a klient nie ma wątpliwości. Jeśli zgodność ze starymi klientami jest wymagana, normalizacja należy do jednej warstwy (wejściowej), a nie do każdego endpointu z osobna.', expect="""Błąd jest w IMPLEMENTACJI serwera, nie w kliencie ani w samym pomyśle unii: schemat z alternatywą „liczba ALBO łańcuch” DOPUSZCZA obie gałęzie, więc łańcuch w cudzysłowach spełnia kontrakt i serwer NIE MA PRAWA go odrzucać — jego walidator jest NIEZGODNY z własnym schematem (akceptuje tylko LICZBY). Najpierw rozdziel trzy warstwy: schemat (co wolno), implementację (co kod robi) i reguły biznesowe (co ma sens). Poprawne rozwiązanie: wybrać JEDEN TYP w kontrakcie i trzymać się go wszędzie. Dla identyfikatorów praktyka mówi: ŁAŃCUCH, bo nie traci precyzji przy dużych wartościach i nie prowadzi zer. Wtedy walidacja jest jednoznaczna, a klient nie ma wątpliwości. Jeśli zgodność ze starymi klientami jest wymagana, normalizacja należy do jednej warstwy (wejściowej), a nie do każdego endpointu z osobna.""")
]


def fill() -> None:
    register(_T)
