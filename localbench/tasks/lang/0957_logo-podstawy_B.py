# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logo-podstawy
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
"""logo-podstawy — Logo: podstawowe polecenia (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _basics(text: str) -> tuple[float, str]:
    """logo-podstawy (F0452/F0453): cztery NIEZALEŻNE znaczenia, każde powiązane
    z etykietą polecenia przez segment tekstu (od etykiety do następnej etykiety).
    Błędna teza o którymkolwiek poleceniu (w tym odwrócone `pd`) tnie wynik ×0,5."""
    import re as _re

    low = (text or "").lower()
    if len(low.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    _etykiety = {"fd": ["fd", "forward"], "rt": ["rt", "right"],
                 "pu": ["pu", "penup", "pen up"], "pd": ["pd", "pendown", "pen down"]}
    _znacz = {
        "fd": ["do przodu", "naprzód", "naprzod", "krok", "ruch", "idzie",
               "forward", "przesuwa"],
        "rt": ["w prawo", "zgodnie z ruchem wskazówek", "zgodnie z ruchem wskazowek"],
        "pu": ["podnie", "do góry", "do gory", "nie rysuje", "podniesione",
               "bez rysowania", "unieś", "unies", "nie zostawia", "nie zostawiał"],
        "pd": ["opu", "w dół", "w dol", "rysuje", "rysowanie", "opuszczone",
               "kreśli", "kresli", "ślad", "slad", "pendown", "pen down"],
    }
    _bledy = {
        "fd": ["nie idzie", "nie rusza", "nie porusza", "cofa", "do tyłu",
               "do tylu", "wstecz", "nie działa", "nie dziala"],
        "rt": ["nie skręca", "nie skreca", "nie obraca", "w lewo",
               "nie działa", "nie dziala"],
        "pu": ["opuszcza", "opu", "w dół", "w dol"],  # znaczenie pd u pu
        "pd": ["nie rysuje", "nie opuszcza", "nie opu", "podnosi", "podnie",
               "do góry", "do gory", "nie działa", "nie dziala", "bez rysowania",
               "nie zostawia", "nie dotyka"],
    }
    _poz: list[tuple[int, int, str]] = []
    for _cmd, _ets in _etykiety.items():
        for _e in _ets:
            for _m in _re.finditer(r"\b" + _re.escape(_e) + r"\b", low):
                _poz.append((_m.start(), _m.end(), _cmd))
    _poz.sort()
    _seg = {c: "" for c in _etykiety}
    for _i, (_, _end, _c) in enumerate(_poz):
        _koniec = _poz[_i + 1][0] if _i + 1 < len(_poz) else len(low)
        segment = low[_end:_koniec]
        if _c in {"fd", "rt"}:
            # Odróżnij operand przy etykiecie od wielkości podanej w wyjaśnieniu.
            operand = _re.match(r"[ \t]*(50|90)(?![\w]|[.,]\d)", segment)
            if operand and operand[1] == {"fd": "50", "rt": "90"}[_c]:
                segment = segment[operand.end():]
        _seg[_c] += " " + segment
    score = 0.0
    kara = False
    opis = []
    for _cmd in ("fd", "rt", "pu", "pd"):
        _s = _seg[_cmd]
        if not _s.strip():
            opis.append(f"{_cmd}=BRAK")
            continue
        _blad = any(_b in _s for _b in _bledy[_cmd])
        if _cmd in {"fd", "rt"}:
            expected = {"fd": "50", "rt": "90"}[_cmd]
            values = _re.findall(r"(?<!\w)[+-]?\d+(?:[.,]\d+)?(?!\w)", _s)
            _blad = _blad or any(_v.replace(',', '.') not in {expected, expected + '.0'} for _v in values)
        if _cmd == "pu" and "rysuje" in _s and "nie rysuje" not in _s:
            _blad = True  # „pu rysuje" — odwrócone znaczenie
        if _blad:
            kara = True
            opis.append(f"{_cmd}=BŁĄD")
            continue
        if any(_z in _s for _z in _znacz[_cmd]):
            score += 0.25
            opis.append(f"{_cmd}=ok")
        else:
            opis.append(f"{_cmd}=bez znaczenia")
    if kara:
        score *= 0.5
    return round(score, 2), " | ".join(opis) + (" | KARA×0,5" if kara else "")

_T: list[Task] = [
    Task(key="logo-podstawy", domain="logo", level=1, lang="pl",
         title="Logo: podstawowe polecenia (banalne)",
         prompt=("Co robią w Logo polecenia `fd 50`, `rt 90`, `pu` i `pd`? Podaj cztery krótkie wyjaśnienia."),
         max_tokens=550,
         evaluator=lambda t, _=(""): _basics(t),
         expect="`fd 50` — żółw idzie 50 kroków do przodu, `rt 90` — obrót w prawo o 90°, `pu` — pióro do góry "
                "(nie rysuje), `pd` — pióro w dół (rysuje).")
]


def fill() -> None:
    register(_T)
