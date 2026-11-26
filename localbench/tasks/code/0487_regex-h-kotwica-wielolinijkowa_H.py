"""regex-h-kotwica-wielolinijkowa — Regex: kotwice a tryb wielolinijkowy (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
import re

_T: list[Task] = [
    Task(key='regex-h-kotwica-wielolinijkowa', domain='regex', difficulty=3, tags=["edge"],
             title='Regex: kotwice a tryb wielolinijkowy (H)',
             prompt='Wzorzec ^\\d+$ nie znajduje liczb w tekście wielolinijkowym. Dlaczego i co zmienić?',
             max_tokens=900,
             evaluator=must_have([
                 ['tryb multiline', 're.m', 'flaga m', 'włącz tryb', 'wlacz tryb'],
                 ['^ i $', 'kotwic', 'początek i koniec', 'poczatek i koniec'],
                 ['nowa linia', 'nowej linii', 'całego tekstu', 'calego tekstu', '\\n'],
             ]),
             solution='Domyślnie w większości silników ^ i $ kotwiczą do POCZĄTKU I KOŃCA CAŁEGO TEKSTU (a w Pythonie $ dopuszcza jeszcze końcowy znak nowej linii). W tekście wielolinijkowym „123\\n456” wzorzec ^\\d+$ nie pasuje, bo po „123” nie ma końca tekstu. Rozwiązanie: włącz tryb MULTILINE (re.M w Pythonie, flaga m w JS/PCRE), wtedy ^ i $ znaczą początek i koniec KAŻDEJ LINII. Alternatywnie można umieścić (?m) na początku wzorca w Pythonie. Uwaga na pułapkę: \\Z (Python) i \\z (PCRE/Java) znaczą twardy koniec tekstu — jeśli chcesz wymagać końca CAŁEGO tekstu, użyj właśnie ich, bo samo $ w trybie wielolinijkowym przestaje to gwarantować.',
             expect='Bez trybu multiline ^/$ dotyczą całego tekstu. Włącz re.M/flagę m; twardy koniec tekstu to \\z/\\Z, nie $.')
]


def fill() -> None:
    register(_T)
