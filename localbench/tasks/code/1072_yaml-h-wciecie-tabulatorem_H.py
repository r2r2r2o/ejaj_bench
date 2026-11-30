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

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='yaml-h-wciecie-tabulatorem', domain='yaml', level=4, tags=["edge"],
             title='YAML: tabulator a wcięcie (H)',
             prompt='Plik YAML z wcięciem tabulatorem nie parsuje się, choć w edytorze wygląda poprawnie. Dlaczego i jaka jest reguła?',
             max_tokens=900,
             evaluator=must_have([
                 ['znak tabulatora', 'tylko spacji', 'wyłącznie spacji', 'wylacznie spacji', 'tabów', 'tabow'],
                 ['spacj', 'spacja'],
                 ['yamllint', 'specyfikacja mówi', 'specyfikacja mowi', 'nie wolno używać', 'specyfikacja yaml', 'parser odrzuca'],
                 ['nie wolno', 'niedozwolon', 'błąd', 'blad', 'zakaz', 'zabrania', 'odrzuca'],
             ]),
             solution="W YAML do WCIĘĆ wolno używać WYŁĄCZNIE SPACJI — znak TABULATORA jest niedozwolony w roli wcięcia (specyfikacja mówi o spacjach, a parsery zgłaszają błąd typu „found character '\\t' that cannot start any token”). W edytorze tabulator wygląda jak kilka spacji, stąd złudzenie poprawności. Reguła: ustal liczbę spacji (najczęściej 2 lub 4) i trzymaj się jej w całym pliku; w edytorze włącz zamianę tabulatora na spacje i pokazywanie białych znaków. Dodatkowa pułapka: w BLOKACH tekstowych (| i >) tabulator jest już treścią, ale wcięcie bloku nadal musi być spacjami. Narzędzia: yamllint wskaże dokładną linię i kolumnę. Podobny problem dotyczy mieszania 2 i 4 spacji w różnych częściach pliku — parser tego nie zgłosi, ale struktura będzie inna, niż wygląda.",
             expect="""YAML dopuszcza w wcięciach tylko spacje — tabulator jest błędem składni, mimo że w edytorze wygląda jak wcięcie. Ustal liczbę spacji i sprawdzaj yamllint.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: znak tabulatora, tylko spacji, wyłącznie spacji, wylacznie spacji, tabów, tabow, nie wolno, niedozwolon, błąd, blad, zakaz, zabrania, odrzuca.""")
]


def fill() -> None:
    register(_T)
