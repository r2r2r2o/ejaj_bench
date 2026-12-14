# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-v-zdanie-prawdziwe-ale-bezuzyteczne
# verifier_kind=rubric_judge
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
"""rozum-v-zdanie-prawdziwe-ale-bezuzyteczne — Rozumowanie: prawdziwe zdanie, z którego nic nie wynika (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

# Karta 133 core-v1: uogólnienie na respondentów i dwa różne mechanizmy, każdy opisany w zdaniu (po 1/3).
_SENTENCES = re.compile(r'[.!?;\n]+|\s\(\d\)\s|\s\d\)\s')
_ONLY_RESPONDENTS = re.compile(
    r'\b(?:tylko|jedynie|wylacznie)\b[^.;\n]{0,50}(?:\b120\b|respondent\w*|odpowiedzial\w*|ankietowan\w*|wypelnil\w*|uczestnik\w*)|'
    r'\bnie\s+(?:jest\s+|sa\s+|byla\s+)?(?:losow\w*|reprezentatywn\w*)|'
    r'\bnie\s+(?:mozna|da\s+sie|wolno)\s+(?:go\s+|tego\s+|wyniku\s+)?(?:uogolni\w*|przeniesc|rozciagnac|ekstrapol\w*)|'
    r'\bnie\s+(?:dotyczy|mowi\w*\s+nic\s+o|opisuje)\s+(?:wszystkich|ogol\w*|calej|4000|4\s000|klientow)')
# Same liczby z polecenia („120 z 4000”) nie są twierdzeniem o zakresie (prompt nie może zaliczać, test_0683).
_MECHANISMS = {
    'dobór środowiskowy': (
        re.compile(r'konferencj\w*|branzow\w*|uczestni\w*'),
        re.compile(r'\b(?:tylko|wylacznie|jedynie)\b|zaangazow\w*|lojaln\w*|entuzjast\w*|zainteresowan\w*|'
                   r'nie\s+(?:sa\s+)?typow\w*|nietypow\w*|inn\w*\s+niz|bardziej|specyficzn\w*|pokryci\w*|operat\w*|'
                   r'nie\s+(?:sa\s+)?reprezentatywn\w*|dob[oó]r\w*|selekc\w*')),
    'samowybór / brak odpowiedzi': (
        re.compile(r'samo-?\s?wyb\w*|samo-?\s?selek\w*|samoselek\w*|ochotnicz\w*|dobrowoln\w*|brak\w*\s+odpowiedz\w*|'
                   r'nie\s+odpowiedzial\w*|non-?response|odpowiedzial\w*\s+(?:tylko|jedynie)|\b3880\b|\b3\s*%'),
        re.compile(r'\bci\b|\bosob\w*|\bktorzy\b|silniejsz\w*|skrajn\w*|zadowolen\w*|chetn\w*|motyw\w*|roznia\w*|'
                   r'bardziej|opini\w*|reszt\w*|pozostal\w*|nie\s+(?:sa\s+)?losow\w*')),
    'zachęta (bon)': (
        re.compile(r'\bbon\w*|nagrod\w*|zachet\w*|kawiarn\w*|gratyfikac\w*|wynagrodzen\w*\s+za'),
        re.compile(r'przyciag\w*|motyw\w*|dla\s+(?:nagrody|bonu)|zachec\w*|bez\s+wzgledu|zawyz\w*|'
                   r'wdzieczn\w*|odwdzieczy\w*|przychyln\w*|pozytywn\w*|bardziej|chetn\w*|uprzejm\w*')),
}
# Teza przeciwna poleceniu: wynik jest reprezentatywny albo zaburzenia nie ma.
_CONTRARY = re.compile(
    r'(?<!\bnie )\b(?:jest|sa|byla)\s+reprezentatywn\w*|\b(?:wiarygodn\w*|prawdziw\w*)\s+dla\s+(?:ogolu|wszystkich|calej)|'
    r'(?<!\bnie )\bmozna\s+(?:go\s+|to\s+|wynik\s+)?(?:uogolnic|przeniesc)|\bnie\s+(?:zaburza\w*|wplywa\w*|znieksztalca\w*)|'
    r'\b(?:dobra|wystarczajac\w*|duza)\s+(?:liczn\w*\s+)?prob\w*')
_NEGATED = re.compile(r'\b(?:nie|bez|ani)\b(?:\s+\w+){0,2}\s*$')


def _described(names: re.Pattern, cue: re.Pattern, sentence: str) -> bool:
    """Mechanizm nazwany w zdaniu z opisem skutku (nie samo słowo z listy), bez zaprzeczenia."""
    hit = names.search(sentence)
    if not hit or _NEGATED.search(sentence[max(0, hit.start() - 25):hit.start()]):
        return False
    rest = (sentence[:hit.start()] + ' ' + sentence[hit.end():])
    return bool(cue.search(rest)) and len(re.findall(r'[^\W\d_]{3,}', sentence)) >= 6


def _true_but_useless(text: str, reference: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text or '')).casefold()
    sentences = [s for s in _SENTENCES.split(body) if s.strip() and not re.match(r'\s*(?:wyjasnij|wskaz)\b', s)]
    if any(_CONTRARY.search(s) for s in sentences):
        return 0.0, 'teza przeciwna: wynik reprezentatywny albo bez zaburzeń'
    scope = any(_ONLY_RESPONDENTS.search(s) for s in sentences)
    found = [name for name, (names, cue) in _MECHANISMS.items() if any(_described(names, cue, s) for s in sentences)]
    score = (scope + min(2, len(found))) / 3
    return score, f'tylko respondenci={scope} | mechanizmy={found}'


# Atrybut dotychczasowego must_have (rejestr i v3 czytają go z evaluatora).
_true_but_useless.requires = [  # type: ignore[attr-defined]
    ["próba", "proba", "próbk", "probk", "reprezentatyw"],
    ["samowyb", "samo-wyb", "zgłosili się", "zglosili sie", "kto chciał", "kto chcial", "nie losow", "ochotnicz"],
    ["konferencj", "uczestnic", "branżow", "branzow", "środowisk", "srodowisk"],
    ["3%", "120", "4 000", "4000", "niewielk", "mała część", "mala czesc", "niski odsetek", "niska stop"],
    ["systematyczn", "obciąż", "obciaz", "stronnicz", "nie jest reprezentatywn"],
]


_T: list[Task] = [
    Task(key="rozum-v-zdanie-prawdziwe-ale-bezuzyteczne", domain="rozumowanie",
             level=5,
             title="Rozumowanie: prawdziwe zdanie, z którego nic nie wynika (V)",
             prompt=(
                 "Firma ogłasza: „90% naszych klientów poleca nas znajomym”. Ankieta została "
                 "rozdana na konferencji branżowej uczestnikom, którzy wypełnili ją w zamian za "
                 "bon do kawiarni; odpowiedziało 120 z 4000 klientów.\n\n"
                 "Zdanie jest prawdziwe. Wyjaśnij, dlaczego nie mówi nic o ogóle klientów, "
                 "i wskaż dwa różne mechanizmy zaburzające wynik."
             ),
             max_tokens=950,
             evaluator=_true_but_useless,
             solution=(
                 "Zdanie jest prawdziwe o tych, którzy odpowiedzieli — i tylko o nich. Problem "
                 "jest w doborze PRÓBY, a nie w arytmetyce: 120 z 4000 to 3%, więc nawet gdyby "
                 "wszystko było w porządku, przedział ufności byłby szeroki, a wynik obciążony. "
                 "Dwa niezależne mechanizmy: (1) SAMOWYBÓR (błąd ochotniczy) — ankietę "
                 "wypełniają ci, którzy mają silniejszą opinię, zwykle skrajną, a zadowoleni "
                 "z biegłym kontaktem klienci po prostu ignorują formularz; (2) dobór ŚRODOWISKOWY "
                 "— respondenci to UCZESTNICY KONFERENCJI BRANŻOWEJ, czyli ludzie zawodowo "
                 "zainteresowani tematem i mocniej zaangażowani w produkt, a nie typowi klienci "
                 "reprezentatywni dla całej bazy. Bon do kawiarni dokłada trzeci mechanizm: "
                 "zachęta przyciąga osoby, które wypełnią ankietę dla nagrody, bez względu na "
                 "opinię. Skutek jest SYSTEMATYCZNY, nie losowy — dlatego nie da się go "
                 "„poprawić” zwiększeniem liczby odpowiedzi: więcej osób z tego samego grona "
                 "wzmacnia obciążenie zamiast je zmniejszać. Zdanie „90% klientów poleca” jest "
                 "więc nadużyciem: poprawna wersja brzmi „90% z 120 uczestników konferencji, "
                 "którzy wypełnili ankietę”."
             ),
             expect="Próba nie jest reprezentatywna: samowybór + środowisko konferencyjne; 3% "
                    "odpowiedzi, obciążenie systematyczne.")
]


def fill() -> None:
    register(_T)
