# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rest-h-idempotencja
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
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
"""rest-h-idempotencja — REST: idempotencja a bezpieczeństwo (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

from localbench.answer_fields import agreed, presentation_text
from localbench.util import fold_diacritics


_REFERENCE = ('a) GET\nb) GET, PUT, DELETE\n'
              'c) Nie. DELETE może zmienić stan przy pierwszym wywołaniu, usuwając zasób. '
              'Kolejne wywołanie nie zmienia już stanu — zasób nadal nie istnieje.')


def _http_semantics(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text).lower())
    markers = list(re.finditer(r'(?m)^\s*([abc])[.):]\s*', body))
    sections: dict[str, list[str]] = {}
    for i, marker in enumerate(markers):
        end = markers[i + 1].start() if i + 1 < len(markers) else len(body)
        sections.setdefault(marker[1], []).append(body[marker.end():end].strip())

    def methods(value):
        parts = re.split(r'\s*(?:[,;/]|\bi\b|\boraz\b)\s*|\s+', value.strip('. '))
        allowed = {'get', 'post', 'put', 'delete', 'patch'}
        return frozenset(parts) if set(parts) <= allowed else None

    safe = agreed(sections.get('a', []), methods) == {'get'}
    idem = agreed(sections.get('b', []), methods) == {'get', 'put', 'delete'}
    rationale = sections.get('c', [])
    def counterexample(value):
        return (bool(re.match(r'nie\b', value))
                and bool(re.search(r'\b(?:delete|put)\b', value))
                and bool(re.search(r'usuwa\w*|zastepuj\w*|zmieni\w*\s+stan', value))
                and bool(re.search(r'idempotent\w*|powtorz\w*|kolejn\w*|nastepn\w*', value)))
    example = bool(rationale) and all(counterexample(v) for v in rationale)
    return sum((safe, idem, example)) / 3, f'metody bezpieczne={safe}, idempotentne={idem}, kontrprzykład={example}'

_T: list[Task] = [
    Task(key="rest-h-idempotencja", domain="rest", level=4, tags=["edge", "statyczna"],
             title="REST: idempotencja a bezpieczeństwo (hard)",
             prompt=(
                 "Rozważ tylko GET, POST, PUT, DELETE i PATCH według semantyki metod HTTP.\n"
                 "a) Które metody są bezpieczne (klient nie żąda zmiany stanu)?\n"
                 "b) Które metody są z definicji idempotentne?\n"
                 "c) Czy drugie kryterium pociąga za sobą pierwsze? Uzasadnij przykładem.\n"
                 "Użyj osobnych wierszy a), b) i c). W a) i b) wypisz tylko nazwy metod."
             ),
             max_tokens=550,
             evaluator=_http_semantics,
             solution=_REFERENCE,
             expect=_REFERENCE)
]


def fill() -> None:
    register(_T)
