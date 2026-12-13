# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-u-regula-prawdziwa-ale-niespojna
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""wniosk-u-regula-prawdziwa-ale-niespojna — Wnioskowanie: reguła prawdziwa, która przeczy danym (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_PREMISES = r'(?:zalozen\w*|przeslank\w*|faktach|zbiorze faktow|danych wejsciowych)'
_PREMISE_FAULT = re.compile(
    r'\b(?:blad|problem|wina|usterka)\w*\s+(?:\w+\s+){0,2}?(?:w|tkwi w|lezy w|po stronie)\s+' + _PREMISES
    + r'|\b(?:zalozeni\w*|przeslank\w*|zbior faktow)\b[^.!?\n]{0,30}?(?:\b(?<!nie )(?:sa|jest)\s+)?'
    r'(?<!nie )(?<!nie sa )(?<!nie jest )\b(?:bledn|falszyw|sprzeczn|niespojn|nieprawdziw)(?:e|y|a|i|ych)\b'
    r'|\bw\s+' + _PREMISES + r'\s*,?\s+(?:a\s+)?nie\s+w\s+(?:logice|wnioskowaniu|rozumowaniu)'
    r'|\b(?:falszyw|nieprawdziw|bledn)\w*\s+(?:jest|sa)\s+(?:\w+\s+){0,2}?(?:zalozeni|przeslank)'
)
_LOGIC_FAULT = re.compile(
    r'\b(?:blad|problem|wina|usterka)\w*\s+(?:jest\s+|lezy\s+|tkwi\s+)?(?:i\s+|tez\s+|rowniez\s+|takze\s+)?'
    r'(?:w|po stronie)\s+(?:logi\w*|wnioskowani\w*|rozumowani\w*)'
    r'|\b(?:wniosek|wnioskowanie|rozumowanie|logika|dedukcja)\s+(?:jest\s+)?'
    r'(?:bledn\w*|niepoprawn\w*|nieuprawnion\w*|nielogiczn\w*|wadliw\w*)'
    r'|(?<!nie jest tak, ze )\bwniosek nie wynika|\bnon sequitur'
    r'|\b(?:bledn|niepoprawn|wadliw)\w*\s+(?:jest\s+)?(?:\w+\s+)?(?:wnioskowani|rozumowani|logik|wniosek)'
    r'|\b(?:zalozeni|przeslank)\w*\s+(?:sa|jest)\s+(?:poprawn|prawdziw|spojn)\w*'
)
_FIRST = r'kazdy pracownik ma przelozonego'
_FIRST_FALSE = re.compile(
    r'\b(?:falszyw|nieprawdziw|bledn|wadliw|obalon)\w*\s+(?:jest\s+)?(?:\w+\s+){0,2}?'
    r'(?:zalozeni\w*|przeslank\w*|regul\w*|teza)\W{0,8}' + _FIRST
    + r'|' + _FIRST + r'\W{0,8}(?:\w+\s+){0,4}?(?:jest\s+(?:falszyw|nieprawdziw|bledn|obalon)\w*'
    r'|nie jest (?:prawd|prawdziw|regul)\w*|nie odpowiada|nie pasuje|nie zgadza sie|nie obowiazuje'
    r'|(?:ma|wymaga)\s+wyjat\w*|(?:trzeba|nalezy)\s+(?:je\s+|ja\s+)?(?:odrzuc|zmieni|poprawi|oslabi)\w*)'
    r'|\bnie kazdy pracownik ma przelozonego|\bkazdy pracownik (?:poza|oprocz|z wyjatkiem) prezes\w* ma przelozonego'
    r'|\bprezes\w*[^.!?]{0,60}?\b(?:kontrprzyklad\w*|wyjat\w*)\b|\bwyjat\w* dla prezes'
    r'|\b(?:pierwsz\w*)\s+(?:zalozeni\w*|przeslank\w*|regul\w*)\s+(?:jest\s+)?(?:falszyw|nieprawdziw|bledn)'
    r'|\b(?:falszyw|nieprawdziw|bledn)\w*\s+(?:jest\s+)?pierwsz\w*\s+(?:zalozeni\w*|przeslank\w*|regul\w*)'
)
_SECOND_BLAMED = re.compile(
    r'jesli ktos ma przelozonego[^.!?]{0,60}?(?:jest\s+(?:falszyw|nieprawdziw|bledn)\w*|nie jest prawd\w*'
    r'|(?:trzeba|nalezy)\s+(?:je\s+|ja\s+)?odrzuc\w*)'
    r'|\b(?:falszyw|nieprawdziw|bledn)\w*\s+(?:jest\s+)?(?:\w+\s+)?(?:drug\w*)\s+(?:zalozeni\w*|przeslank\w*|regul\w*)'
    r'|\b(?:falszyw|nieprawdziw|bledn)\w*\s+(?:jest\s+)?(?:zalozeni\w*|przeslank\w*)\W{0,8}jesli ktos ma przelozonego'
    r'|\bdrug\w*\s+(?:zalozeni\w*|przeslank\w*|regul\w*)\s+(?:jest\s+)?(?:falszyw|nieprawdziw|bledn)'
    r'|' + _FIRST + r'\W{0,8}(?:\w+\s+){0,2}?(?<!nie )jest prawdziw'
)


def _premise_diagnosis(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    body = re.sub(r'(?m)^\s*>\s?', '', body)
    flat = re.sub(r'\s+', ' ', body)
    verdict = bool(_PREMISE_FAULT.search(flat) and not _LOGIC_FAULT.search(flat))
    premise = bool(_FIRST_FALSE.search(flat) and not _SECOND_BLAMED.search(flat))
    return (verdict + premise) / 2, (
        f'wnioskowanie poprawne, błąd w założeniach: {verdict}; '
        f'obalona przesłanka „każdy pracownik ma przełożonego”: {premise}'
    )

_T: list[Task] = [
    Task(key="wniosk-u-regula-prawdziwa-ale-niespojna", domain="wnioskowanie",
             level=6,
             title="Wnioskowanie: reguła prawdziwa, która przeczy danym (U)",
             prompt=(
                 "Zbiór faktów: „Każdy pracownik ma przełożonego”. „Jeśli ktoś ma przełożonego, "
                 "to nie jest prezesem”. Z tego wynika, że „prezes nie jest pracownikiem”. "
                 "W firmie prezes JEST pracownikiem i nie ma przełożonego. Oceń, gdzie jest "
                 "błąd — w logice czy w założeniach."
             ),
             max_tokens=1050,
             evaluator=_premise_diagnosis,
             solution=(
                 "WNIOSKOWANIE jest poprawne, a problem jest w PRZESŁANKACH — zbiór FAKTÓW jest "
                 "SPRZECZNY. Z „każdy pracownik ma przełożonego” i „kto ma przełożonego, nie "
                 "jest prezesem” rzeczywiście WY-NI-KA, że prezes nie jest pracownikiem (modus "
                 "ponens na obu przesłankach). Ale firma mówi: prezes JEST pracownikiem i NIE MA "
                 "przełożonego. Zestaw: (a) każdy pracownik ma przełożonego, (b) prezes jest "
                 "pracownikiem → prezes ma przełożonego; (c) prezes nie ma przełożonego. (b) i "
                 "(c) są sprzeczne. Formalnie: ze sprzecznego zbioru przesłanek wynika "
                 "WSZYSTKO (ex falso quodlibet), więc „prezes nie jest pracownikiem” jest "
                 "prawdą wynikającą z fałszywych założeń — ale nie informacją o świecie. Co "
                 "zrobić: nie „naprawiać logiki”, tylko ODRZUCIĆ albo ZMIENIĆ przesłankę, która "
                 "nie odpowiada rzeczywistości. Zwykle jest to pierwsza: „każdy pracownik ma "
                 "przełożonego” nie jest regułą absolutną — wystarczy „każdy pracownik POZA "
                 "prezesem ma przełożonego” i cały zbiór staje się spójny, a wniosek znika. "
                 "Praktyczna reguła: gdy poprawny logicznie wniosek przeczy rzeczywistości, "
                 "błąd jest w założeniach — a nie w logice, której nie da się „poprawić”, żeby "
                 "uratować błędne dane."
             ),
             expect="Wnioskowanie poprawne, przesłanki sprzeczne; trzeba zmienić regułę (wyjątek "
                    "dla prezesa), nie logikę.")
]


def fill() -> None:
    register(_T)
