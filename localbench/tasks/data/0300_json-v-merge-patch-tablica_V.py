# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-v-merge-patch-tablica
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""json-v-merge-patch-tablica — JSON: merge patch a tablice (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re
from localbench.util import fold_diacritics
from localbench.static_eval import must_have, reject_specific_claim

def _wymaga_tezy(base, needles, label):
    """Brak rozpoznanej kluczowej tezy tnie do 0.5 (F0478: wynik [3]).

    must_have z N grupami przepuszcza N-1/N, a odpowiedź bez sedna
    (np. bez wyniku obliczenia) nie może przechodzić.
    """
    import re
    from localbench.util import fold_diacritics
    rx = [re.compile(n, re.I) for n in needles]

    def _ev(text, reference=''):
        score, detail = base(text, reference)
        body = fold_diacritics(text or '')
        if not any(p.search(body) for p in rx):
            return min(score, 0.5), f'brak tezy ({label}): ' + detail
        return score, detail

    _ev.requires = getattr(base, 'requires', [])
    return _ev

_T: list[Task] = [
    Task(key="json-v-merge-patch-tablica", domain="json", level=5, tags=["statyczna"],
             title="JSON: merge patch a tablice (very hard)",
             prompt=(
                 "Merge Patch (RFC 7386): `{\"lista\": [1, 2], \"x\": 1}` + "
                 "`{\"lista\": [3], \"x\": null}`.\n"
                 "a) Jaki dokument powstanie?\n"
                 "b) Jaki efekt daje wartość null w tym formacie?\n"
                 "c) Czy tablice są scalane element po elemencie?\n"
                 "d) Czym różni się ten format od formatu opartego na listach operacji?"
             ),
             max_tokens=650,
             # F0478: wynik [3] punktowany osobno od reguł — „lista" jest
             # w prompcie, więc sama nie świadczy; zły wynik [4] i brak [3]
             # zbijają do 0.5 (pytanie a) bez odpowiedzi to nie odpowiedź).
             evaluator=_wymaga_tezy(reject_specific_claim(must_have([
                 ["[3]", "[ 3]", "[3 ]"],
                 ["usuwa", "znika", "znika"],
                 ["zastęp", "zastep", "nadpis"],
                 ["json patch", "rfc 6902"],
                 ["zamian", "zamiast", "całkowit", "w całości", "w calosci"],
             ]), ["\\[4\\]", "\"lista\":\\s*\\[1,\\s*2\\][^.]{0,40}wynik",
                   "wynik[^.]{0,40}\\[1,\\s*2\\]"]), ["\\[\\s*3\\s*\\]"], "wynik [3]"),
             solution=(
                 'a) Wynik: `{"lista": [3]}` — `lista` zostaje ZASTĄPIONA przez [3], '
                 'a `x` znika.\n'
                 'b) `x: null` w merge patch USUWA klucz (null znaczy „usuń”, nie '
                 '„ustaw na null”).\n'
                 'c) NIE — tablice są zastępowane w całości, nigdy scalane element po '
                 'elemencie.\n'
                 'd) JSON Patch (RFC 6902) to lista OPERACJI (add/replace/remove/test) — ZAMIANA '
                 'na wskaźnikach JSON Pointer; merge patch to dokument opisujący stan — '
                 'prostszy, ale mniej precyzyjny.'
             ),
             expect="""{"lista":[3]}; null usuwa x; tablice zastępowane; JSON Patch = operacje.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zamian, zamiast, całkowit, w całości, w calosci.""")
]


def fill() -> None:
    register(_T)
