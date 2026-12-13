# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-h-wielolinijkowy-tekst
# verifier_kind=rubric_judge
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
"""yaml-h-wielolinijkowy-tekst — YAML: `|` a `>` (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_SYMBOL = re.compile(r'(?P<pipe>\||\bpionow\w*\s+kresk\w*|\bliteral\w*)|'
                     r'(?P<gt>>|\bnawias\w*\s+katow\w*|\bznak\w*\s+wiekszosci|\bfolded\b)')
_CLAUSE = re.compile(r',|;|:|\s[-–—]\s|\s(?:a|natomiast|zas|podczas gdy|whereas|while)\s')
_KEEP = re.compile(r'(?<!\bnie )\b(?:zachowuj\w*|zostawia\w*|pozostawia\w*|utrzymuj\w*|preserv\w*|keeps?)\b'
                   r'[^.;]{0,40}?(?:now\w*\s+lini\w*|znak\w*\s+(?:nowej\s+linii|konca\s+(?:wiersza|linii))|'
                   r'podzial\w*|lamani\w*|przejsci\w*|wiersz\w*|lini\w*|newline\w*|line breaks?)|'
                   r'\bkazd\w*\s+(?:linia|wiersz)\w*\s+(?:zostaje\s+|jest\s+)?osobn\w*|\bdoslown\w*')
_FOLD = re.compile(r'(?<!\bnie )\b(?:zamieni\w*|zamienia\w*|zastepuj\w*|skleja\w*|lacz\w*|zwija\w*|sklada\w*|'
                   r'replace\w*|join\w*|fold\w*)\b[^.;]{0,60}?(?:spacj\w*|odstep\w*|jedn\w*\s+lini\w*|'
                   r'jeden\s+wiersz|akapit\w*|ciagl\w*|space\w*)')
_SCRIPT = re.compile(r'(?<!\bnie )\b(?:skrypt\w*|polecen\w*|komend\w*|shell\w*|bash\w*|script\w*|command\w*)')
_DESC = re.compile(r'(?<!\bnie )\b(?:opis(?:u|ow|y|ach|em|ie|owego|owy|owych|owe|owym)?\b|proz\w*|akapit\w*|'
                   r'description\w*|prose\b|dokumentacj\w*)')


def _owned(body: str) -> dict[str, str]:
    """Tekst każdego zapisu: zdanie dzielimy na człony; człon bez symbolu należy do
    ostatniego symbolu w zdaniu, a przed pierwszym symbolem — do następnego."""
    owned = {'pipe': '', 'gt': ''}
    for sentence in re.split(r'(?<=[.!?])\s+|\n+', body):
        clauses, current, pending = _CLAUSE.split(sentence), None, []
        for clause in clauses:
            marks = list(_SYMBOL.finditer(clause))
            if not marks:
                if current:
                    owned[current] += ' ' + clause
                else:
                    pending.append(clause)
                continue
            for i, mark in enumerate(marks):
                symbol = mark.lastgroup
                end = marks[i + 1].start() if i + 1 < len(marks) else len(clause)
                head = clause[:mark.start()] if i == 0 else ''
                owned[symbol] += ' ' + ' '.join(pending) + ' ' + head + ' ' + clause[mark.end():end]
                pending, current = [], symbol
    return owned


def _block_scalars(text: str, _ref: str = '') -> tuple[float, str]:
    """Cztery części po 0,25: `|` zachowuje nowe linie, `>` zamienia je na spacje,
    `|` do skryptu, `>` do opisu. Własność lub zastosowanie przypisane drugiemu zapisowi nie liczy się."""
    body = fold_diacritics(presentation_text(text)).casefold()
    # Puste linie zachowują oba zapisy; to nie jest własność odróżniająca `|`.
    owned = _owned(re.sub(r'\bpust\w*\s+(?:lini|wiersz)\w*', 'puste', body))
    pipe, gt = owned['pipe'], owned['gt']
    parts = {
        '| zachowuje nowe linie': bool(_KEEP.search(pipe)) and not _FOLD.search(pipe),
        '> zamienia je na spacje': bool(_FOLD.search(gt)) and not _KEEP.search(gt),
        '| do skryptu': bool(_SCRIPT.search(pipe)) and not _SCRIPT.search(gt),
        '> do opisu': bool(_DESC.search(gt)) and not _DESC.search(pipe),
    }
    return sum(parts.values()) / 4, ', '.join(f'{k}: {"tak" if v else "nie"}' for k, v in parts.items())

_T: list[Task] = [
    Task(key="yaml-h-wielolinijkowy-tekst", domain="yaml", level=4, tags=["edge", "statyczna"],
             title="YAML: `|` a `>` (hard)",
             prompt=(
                 "W konfiguracji jest blok tekstu opisowego i skrypt wielolinijkowy. Czym różni się "
                 "zapis z pionową kreską od zapisu ze znakiem `>` i który wybrać gdzie?"
             ),
             max_tokens=500,
             evaluator=_block_scalars,
             solution=(
                 "Pionowa kreska (`|`) zachowuje NOWE LINIE — każda linia zostaje osobną linią, "
                 "więc nadaje się do SKRYPTÓW i poleceń. Nawias kątowy (`>`) ZŁOŻENIE (folded): "
                 "pojedyncze nowe linie zamienia na SPACJE, więc daje ciągły akapit — dobry do "
                 "OPISÓW/prozy. Dodatkowo `|-` ucina końcowy znak nowej linii, a `>+` go zachowuje."
             ),
             expect="""| zachowuje nowe linie (skrypty), > skleja spacjami (akapity).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: skryptów i poleceń, skryptow i polecen, polecenia do wykonania, uruchomienie, shebang, skrypt powłoki, skrypt powloki.""")
]


def fill() -> None:
    register(_T)
