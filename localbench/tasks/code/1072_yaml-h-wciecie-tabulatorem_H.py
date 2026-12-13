# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-h-wciecie-tabulatorem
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
"""yaml-h-wciecie-tabulatorem — YAML: tabulator a wcięcie (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_TAB = r'(?:\btab\w*|tabulator\w*|\\t\b|\bu\+0009)'
_FORBIDDEN = (r'niedozwolon\w*|zabroni\w*|zabrania\w*|\bnie wolno\b|\bnie (?:jest |sa )?dozwolon\w*'
              r'|\bnie dopuszcza\w*|\bnie (?:moze|moga|mozna)\b|\bnie akceptuj\w*|odrzuca\w*|nielegaln\w*'
              r'|forbidden|not allowed|(?:zglasza|rzuca|daje|powoduje|konczy sie)\w*[^.;\n]{0,15}\bblad\w*'
              r'|\bblad\w* (?:skladni|parsowani|parsera)\w*|\bbled\w* (?:skladni|parsowani|parsera)\w*')
_EDITOR = (r'(?:edytor\w*|editor|\bide\b|wyswietla\w*|wyglada\w*|renderuj\w*|pokazuj\w*)')
_LOOKS = r'(?:\bjak\b|niczym|nieodroz\w*|identyczn\w*|spacj\w*|odstep\w*|szerok\w*|bial\w* znak\w*|niewidoczn\w*)'
_RULE = (r'(?:tylko|wylacznie|jedynie|only)\s+(?:\w+\s+){0,2}spacj\w*|spacj\w*\s+(?:tylko|wylacznie|jedynie)'
         r'|(?:uzywaj|stosuj|wcinaj|wcina\w*|wciec\w*|wciecia)\w*\s+(?:\w+\s+){0,2}spacj\w*'
         r'|wymagan\w*\s+(?:sa\s+)?spacj\w*|spacj\w*\s+(?:sa\s+)?wymagan\w*|(?:zamien|zamian)\w*\s+(?:\w+\s+){0,2}' + _TAB + r'[^.;\n]{0,20}\bna\s+spacj\w*|spaces? only|only spaces')
_CONTRARY = (r'(?:uzywaj|stosuj|wcinaj)\w*\s+(?:\w+\s+){0,2}' + _TAB + r'|zawsze\s+' + _TAB
             + r'|wymaga\w*\s+(?:\w+\s+){0,2}' + _TAB + r'|' + _TAB + r'[^.;\n]{0,20}\bsa\s+(?:wymagan|dozwolon)')


def _tab_indent(text: str, _ref: str = '') -> tuple[float, str]:
    """Trzy części, po 1/3: tabulator jest niedozwolony we wcięciu (parser go odrzuca),
    edytor pokazuje go jak spacje (stąd złudzenie), reguła: wcięcia wyłącznie spacjami.
    Zalecenie tabulatora zeruje część o zakazie i regułę."""
    body = fold_diacritics(presentation_text(text)).casefold()
    clauses = [c for c in re.split(r'[;\n!?]|\.(?=\s|$)', body) if c.strip()]
    contrary = bool(re.search(_CONTRARY, body))
    forbidden = any(re.search(_TAB, c) and re.search(_FORBIDDEN, c) for c in clauses) and not contrary
    editor = any(re.search(_TAB, c) and re.search(_EDITOR, c) and re.search(_LOOKS, c) for c in clauses)
    rule = bool(re.search(_RULE, body)) and not contrary
    checks = {'zakaz tabulatora': forbidden, 'złudzenie w edytorze': editor, 'tylko spacje': rule}
    return sum(checks.values()) / 3, ' | '.join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


_T: list[Task] = [
    Task(key='yaml-h-wciecie-tabulatorem', domain='yaml', level=4, tags=["edge"],
             title='YAML: tabulator a wcięcie (H)',
             prompt='Plik YAML z wcięciem tabulatorem nie parsuje się, choć w edytorze wygląda poprawnie. Dlaczego i jaka jest reguła?',
             max_tokens=900,
             evaluator=_tab_indent,
             solution="W YAML do WCIĘĆ wolno używać WYŁĄCZNIE SPACJI — znak TABULATORA jest niedozwolony w roli wcięcia (specyfikacja mówi o spacjach, a parsery zgłaszają błąd typu „found character '\\t' that cannot start any token”). W edytorze tabulator wygląda jak kilka spacji, stąd złudzenie poprawności. Reguła: ustal liczbę spacji (najczęściej 2 lub 4) i trzymaj się jej w całym pliku; w edytorze włącz zamianę tabulatora na spacje i pokazywanie białych znaków. Dodatkowa pułapka: w BLOKACH tekstowych (| i >) tabulator jest już treścią, ale wcięcie bloku nadal musi być spacjami. Narzędzia: yamllint wskaże dokładną linię i kolumnę. Podobny problem dotyczy mieszania 2 i 4 spacji w różnych częściach pliku — parser tego nie zgłosi, ale struktura będzie inna, niż wygląda.",
             expect="""YAML dopuszcza w wcięciach tylko spacje — tabulator jest błędem składni, mimo że w edytorze wygląda jak wcięcie. Ustal liczbę spacji i sprawdzaj yamllint.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: znak tabulatora, tylko spacji, wyłącznie spacji, wylacznie spacji, tabów, tabow, nie wolno, niedozwolon, błąd, blad, zakaz, zabrania, odrzuca.""")
]


def fill() -> None:
    register(_T)
