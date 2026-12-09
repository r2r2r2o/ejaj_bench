# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-u-format-liczbowy
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""instr-u-format-liczbowy — Instrukcje: format liczbowy i zaokrąglanie (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


# ── Ogłoszenie wyniku kontra wzmianka o wartości (F0193) ────────────────────
# Wersja v1 wymagała wartości bezpośrednio po `wynik` albo na początku linii, więc
# KAŻDĄ wzmiankę traktowała jak ogłoszenie. Odpowiedź w pełni poprawna —
# „…więc wynik zaokrąglenia to 3,33 … nie wolno poprawiać wyniku 3,3 przez samo
# dopisanie zera…” — dawała zbiór {3,3} i zero punktów (F0193 w
# `JSONdata/test_data/fixtures/f0145_f0198_original.json`), mimo że podaje wynik
# 3,33, separator i pułapkę zaokrąglania.
#
# Rozerwanie: OGŁOSZENIE to wartość po łączniku (`wynik … to X`, `wynik: X`) albo
# liczba stanowiąca całą linię; wzmianki („wyniku 3,3”) ogłoszeniami nie są, więc nie
# mogą zdyskwalifikować odpowiedzi. Brak jakiegokolwiek ogłoszenia nadal odrzuca — to
# jedyna obrona przed odpowiedzią, która poda zły wynik LICZBĄ CAŁKOWITĄ
# (`Wynik: 987654321. Odrzucono 3,33.`): wzorzec wartości wymaga separatora
# dziesiętnego, więc całkowitej nie przechwytuje i bez tej gałęzi taka odpowiedź
# dostałaby pełny punkt za samą wzmiankę o 3,33 (próbki `numeric_*` w manifeście).
# Bez osobnego testu „czy 3,33 w ogóle występuje” — jest redundantny (ogłoszona
# wartość zawsze siedzi w tekście), a pułapka na nim kosztowała już zero dla
# odpowiedzi kończącej zdanie kropką po liczbie.
# Dzięki klauzuli `_DOPISANIE_ZERA` poniżej odrzucenie starego wzorca ze
# `shard04_reference_cases.json` (test_1218 wymaga < 2/3) jest merytoryczne: tamten
# tekst nakazuje dopisywanie zera, czyli popełnia błąd, którego to zadanie pilnuje.
# Łączniki ogłoszenia: dwukropek/znak równości, „to" oraz bezokoliczniki-orzeczniki
# typu „wynosi", „równa się". Okno {0,4} jest wymuszone przez zdanie z realnej
# odpowiedzi (`JSONdata/test_data/odpowiedzi-proba.json`): „Wynik dzielenia 10 przez 3
# wynosi 3,33" ma CZTERY wyrazy między „wynik" a wartością, więc przy {0,2} cała ta
# odpowiedź nie miała żadnego ogłoszenia i dostawała 0,000 mimo poprawnego wyniku i
# omówionych pułapek zapisu. Zmierzone: stary i nowy gradr różniły się na 10 zamrożonych
# tekstach tego klucza WYŁĄCZNIE tym jednym przypadkiem.
_OGLOSZONY = re.compile(
    r'(?:^[\t ]*(?=\d)|\bwynik\w*(?:[ \t]+\w+){0,4}?[ \t]*'
    r'(?:[:=]|\bto\b|\bwynosi\w*|\browna\w*(?:[ \t]+sie)?))[ \t]*'
    r'(\d+[.,][ \t]*\d+)(?![\d.,]\d)', re.M)
# Twierdzenie, że 3,3 zmienia się w 3,33 przez dopisanie zera. Zaprzeczenie liczymy
# oknem przed dopasowaniem: polska negacja nie mieści się w lookbehindzie o stałej
# szerokości, a użyta w poprawnej odpowiedzi forma rzeczownikowa „dopisanie zera”
# celowo tu nie występuje.
_DOPISANIE_ZERA = re.compile(r'\b(?:trzeba|naleza|nalezy|wystarczy|mozna)\s+dopisac\s+zero\b')
_PRZECZENIE = re.compile(r'\b(?:nie|nigdy)\b')


def _twierdzenie_o_dopisanie_zera(body: str):
    for m in _DOPISANIE_ZERA.finditer(body):
        if not _PRZECZENIE.search(body[max(0, m.start() - 20):m.start()]):
            return m
    return None


def _rounded_result(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).lower()
    # Znaczniki pogrubienia/kursywy sklejacze liczby z sąsiadami (`**3,33**`), więc
    # zjedzenie ich przy cyfrach jest neutralne dla każdej pozostałej klauzuli —
    # żadna z nich nie szuka `*` i nie zależy od pozycji znaku.
    body = re.sub(r'[*_`]{1,3}(\d)', r'\1', body)
    body = re.sub(r'(\d)[*_`]{1,3}', r'\1', body)
    ogloszone = _OGLOSZONY.findall(body)
    if not ogloszone or any(wartosc != '3,33' for wartosc in ogloszone):
        return 0.0, 'wymagany wynik 3,33 z przecinkiem i bez spacji'
    rounding = re.search(r'\b(?:trzeci\w* (?:cyfr\w*|miejsc\w*)|po dwoch cyfrach\b[^.\n]{0,40}\bkolejna)\b', body)
    pitfall = re.search(r'\b(?:kropk\w*|separator\w*|przecin\w*|spacj\w*|jedno miejsce|dopis\w* zero)\b', body)
    wrong = re.search(
        r'\b(?<!nie )zaokragl\w* (?:wynik )?w gore\b'
        r'|\btrzeci\w* cyfra (?:to|jest) (?:[0124-9]|zero|jeden|dwa|cztery|piec|szesc|siedem|osiem|dziewiec)\b',
        body,
    )
    wrong = wrong or _twierdzenie_o_dopisanie_zera(body)
    if rounding and pitfall and not wrong:
        return 1.0, 'wynik i wyjaśnienie zaokrąglenia oraz formatu'
    return 0.5, 'poprawny wynik bez omówienia zaokrąglenia i pułapek zapisu'

_T: list[Task] = [
    Task(key="instr-u-format-liczbowy", domain="instrukcje", level=6, tags=["statyczna"],
             title="Instrukcje: format liczbowy i zaokrąglanie (ultra hard)",
             prompt=(
                 "Polecenie: „podaj wynik 10/3 z dokładnością do dwóch miejsc po przecinku, "
                 "z przecinkiem jako separatorem i bez spacji”. Wykonaj i omów pułapki."
             ),
             max_tokens=700,
             evaluator=_rounded_result,
             solution=(
                 "10/3 to 3,3333… (ułamek dziesiętny okresowy); trzecie miejsce to 3, "
                 "więc po zaokrągleniu do dwóch miejsc wynik to 3,33. Separator to przecinek; "
                 "zapis jest bez spacji. Zapis 3,3 ma tylko jedno miejsce; trzeba wrócić "
                 "do obliczenia i zaokrąglić do 3,33, a nie dopisywać zero, gdyż 3,30 "
                 "jest inną wartością niż właściwy wynik."
             ),
             expect="""3,33 — przecinek, dwa miejsca, bez spacji; zaokrąglenie patrzy na trzecią cyfrę.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: trzecie miejsce, trzecia cyfra, zaokraglenie w dol, zaokrąglenie w dół, okresow, nieskonczon, 0,3333, ulamek dziesietny.""")
]


def fill() -> None:
    register(_T)
