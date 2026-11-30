# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=regex-h-kotwica-wielolinijkowa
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
"""regex-h-kotwica-wielolinijkowa — Regex: kotwice a tryb wielolinijkowy (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
import re

_T: list[Task] = [
    Task(key='regex-h-kotwica-wielolinijkowa', domain='regex', level=4, tags=["edge"],
             title='Regex: kotwice a tryb wielolinijkowy (H)',
             prompt='Wzorzec ^\\d+$ nie znajduje liczb w tekście wielolinijkowym. Dlaczego i co zmienić?',
             max_tokens=900,
             evaluator=must_have([
                 ['tryb multiline', 're.m', 'flaga m', 'włącz tryb', 'wlacz tryb'],
                 ['^ i $', 'kotwic', 'początek i koniec', 'poczatek i koniec'],
                 ['nowa linia', 'nowej linii', 'całego tekstu', 'calego tekstu', '\\n'],
             ]),
             solution='Domyślnie w większości silników ^ i $ kotwiczą do POCZĄTKU I KOŃCA CAŁEGO TEKSTU (a w Pythonie $ dopuszcza jeszcze końcowy znak nowej linii). W tekście wielolinijkowym „123\\n456” wzorzec ^\\d+$ nie pasuje, bo po „123” nie ma końca tekstu. Rozwiązanie: włącz tryb MULTILINE (re.M w Pythonie, flaga m w JS/PCRE), wtedy ^ i $ znaczą początek i koniec KAŻDEJ LINII. Alternatywnie można umieścić (?m) na początku wzorca w Pythonie. Uwaga na pułapkę: \\Z (Python) i \\z (PCRE/Java) znaczą twardy koniec tekstu — jeśli chcesz wymagać końca CAŁEGO tekstu, użyj właśnie ich, bo samo $ w trybie wielolinijkowym przestaje to gwarantować.',
             expect=r"""Bez trybu multiline ^/$ dotyczą całego tekstu. Włącz re.M/flagę m; twardy koniec tekstu to \z/\Z, nie $.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: ^ i $, kotwic, początek i koniec, poczatek i koniec.""")
]


def fill() -> None:
    register(_T)
