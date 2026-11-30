# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ts-u-generyki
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
"""ts-u-generyki — TypeScript: generyki i inferencja (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re
from localbench.util import fold_diacritics
from localbench.static_eval import must_have

def _z_capem_runtime(base, needles):
    """F0472: brak tezy o runtime tnie do 0.5 (must_have z N grupami
    przepuszcza N-1/N, a rozjazd typ-vs-runtime to sedno zadania)."""
    import re
    from localbench.util import fold_diacritics
    rx = [re.compile(n, re.I) for n in needles]

    def _ev(text, reference=''):
        score, detail = base(text, reference)
        body = fold_diacritics(text or '')
        if not any(p.search(body) for p in rx):
            return min(score, 0.5), 'brak tezy o runtime: ' + detail
        return score, detail

    _ev.requires = getattr(base, 'requires', [])
    return _ev

_T: list[Task] = [
    Task(key="ts-u-generyki", domain="typescript", level=6, tags=["statyczna"],
             title="TypeScript: generyki i inferencja (ultra hard)",
             prompt=(
                 "`function first<T>(arr: T[]): T { return arr[0]; }`\n"
                 "a) Co się stanie dla `first([])`?\n"
                 "b) Dlaczego `first<string>([])` jest OK?\n"
                 "c) Jak zadeklarować, że tablica może być pusta?\n"
                 "d) Co robi `keyof` i jak go użyć z parametrem typu?"
             ),
             max_tokens=750,
             # F0472: arr[0] pustej tablicy to RUNTIME undefined — także przy
             # jawnym T=string. Deklarowany typ kłamie bez noUncheckedIndexedAccess.
             evaluator=_z_capem_runtime(must_have([
                 ["never", "unknown"],
                 ["pust", "empty", "brak element"],
                 ["undefined", "opcjonaln"],
                 ["keyof", "klucz"],
                 ["inferencj", "wywniosk", "domyśln", "domysl"],
                 ["t = never", "nigdy", "pusta tablica"],
                 ["runtime", "wykonani", "faktycznie zwraca", "naprawdę zwraca",
                  "naprawde zwraca", "kłam", "klam", "myli", "myląc", "mylac",
                  "nouncheckedindexedaccess", "no unchecked"],
             ]), ["runtime", "wykonani", "faktycznie zwraca", "naprawde zwraca",
                   "klam", "myli", "mylac", "nouncheckedindexedaccess"]),
             solution=(
                 'a) `first([])` inferuje `T = never` (pusta tablica nie dostarcza typu) '
                 'albo `unknown` — a w RUNTIME `arr[0]` to po prostu `undefined`, bo indeks '
                 '0 nie istnieje. Deklarowany typ nic nie mówi o tym, co FAKTYCZNIE WRACA.\n'
                 'b) `first<string>([])` jawnie podaje `T`, więc kompilator przyjmuje '
                 '`string[]` i deklaruje `string` — ale RUNTIME i tak zwraca `undefined`. '
                 'Typ „string” MYLI bez `noUncheckedIndexedAccess`: kompilator ufa adnotacji, '
                 'a wykonanie daje pustkę.\n'
                 'c) Zadeklarować `first<T>(arr: T[]): T | undefined` — wtedy pusta '
                 'tablica jest jawnie obsłużona (albo włączyć `noUncheckedIndexedAccess`, '
                 'by indeksowanie zawsze doklejało `undefined`).\n'
                 'd) `keyof` działa z parametrem typu: `keyof T` daje unię nazw kluczy typu T: `function get<T, K extends '
                 'keyof T>(obj: T, key: K): T[K]` — pozwala bezpiecznie indeksować '
                 'obiekt po kluczu i wywnioskować typ wartości.'
             ),
             expect="""T = never dla []; runtime undefined mimo typu; T | undefined; keyof + K extends keyof T.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: pust, empty, brak element, inferencj, wywniosk, domyśln, domysl.""")
]


def fill() -> None:
    register(_T)
