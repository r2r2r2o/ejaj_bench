# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logo-rekurencja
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""logo-rekurencja — Logo: rekurencja (drzewo)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import math
from localbench.logo import run_logo
import re

def _extract_logo(text: str) -> str:
    """Wyciąga kod Logo z odpowiedzi: blok ```logo / ```text / ``` — albo cały tekst."""
    import re

    body = text or ""
    blocks = re.findall(r"```[a-zA-Z0-9_+-]*\s*\n(.*?)```", body, flags=re.S)
    if blocks:
        return blocks[0]
    return body

def _tree(text: str) -> tuple[float, str]:
    """Drzewo rekurencyjne n=2: 6 odcinków po 10 (3 wywołania · fd+bk)."""
    import re as _re

    src = _extract_logo(text)
    if not src.strip():
        return 0.0, "brak kodu Logo"
    # F0450: wymagana REKURENCJA (drzewo wywołuje drzewo w ciele definicji)
    # i jawne wywołanie `drzewo 2` — atrapa `to x :n` + prosta linia przechodziła.
    _def = _re.search(r"to\s+drzewo\b(.*?)end\b", src, _re.S | _re.I)
    if not _def or "drzewo" not in _def.group(1).lower():
        return 0.0, "brak rekurencyjnej definicji `to drzewo` (ciało ma wywoływać drzewo)"
    if not _re.search(r"^\s*drzewo\s+2\b", src, _re.M | _re.I):
        return 0.0, "brak jawnego wywołania `drzewo 2`"
    result = run_logo(src)
    if not result["ok"]:
        return 0.0, f"błąd wykonania: {result['error']}"
    segs = result["segments"]
    # n=2: wywołania z n>0: 1 (n=2) + 2 (n=1) = 3; każde rysuje fd 10 i bk 10 => 6 odcinków po 10
    drawn = [v for v in result["lengths"] if abs(v - 10) < 1e-6]
    if len(segs) == 0:
        return 0.0, "program nic nie narysował"
    if len(drawn) != 6:
        return 0.0, f"narysowano {len(drawn)} odcinków po 10, oczekiwano 6 (3 wywołania · fd+bk)"
    # drzewo musi realnie rozgałęziać się w dwóch wymiarach i sięgać ~18,66 w górę
    xs = [pt[0] for seg in segs for pt in seg]
    ys = [pt[1] for seg in segs for pt in seg]
    if max(ys) - min(ys) < 17.0 or max(xs) - min(xs) < 8.0:
        return 0.0, (f"kształt nie przypomina drzewa (wysokość {max(ys) - min(ys):.1f}, "
                     f"szerokość {max(xs) - min(xs):.1f}; oczekiwano ~18,7 i ~18,7)")
    # F0450: węzeł rozgałęzienia to co najmniej 2 RÓŻNE kierunki (prostej,
    # bez orientacji fd/bk) spotykające się w jednym punkcie — sama krotność
    # końcówek przepuszczała prostą linię tam-i-z-powrotem.
    _dirs: dict[tuple[float, float], list[float]] = {}
    for a, b in segs:
        _ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) % 180.0
        for pt in (a, b):
            key = (round(pt[0], 6), round(pt[1], 6))
            _dirs.setdefault(key, []).append(_ang)
    _branched = False
    for angs in _dirs.values():
        for i in range(len(angs)):
            for j in range(i + 1, len(angs)):
                _d = abs(angs[i] - angs[j]) % 180.0
                if 10.0 < _d < 170.0:
                    _branched = True
    if not _branched:
        return 0.0, "brak rozgałęzienia (wszystkie odcinki współliniowe — to nie drzewo)"
    return 1.0, "poprawnie: 6 odcinków z rozgałęzieniami na dwóch poziomach"

_T: list[Task] = [
    Task(key="logo-rekurencja", domain="logo", level=3, lang="pl",
         title="Logo: rekurencja (drzewo)",
         prompt=("Napisz procedurę `drzewo :n`, która dla n = 0 nic nie robi, a dla n > 0 rysuje pień "
                 "(fd 10), skręca w lewo 30°, wywołuje się z :n - 1, skręca w prawo 60°, znów wywołuje "
                 "się z :n - 1, wraca skrętem w lewo 30° i cofa się (bk 10). Wywołaj `drzewo 2`. "
                 "Zwróć kod w ```logo."),
         max_tokens=800,
         evaluator=lambda t, _=(""): _tree(t),
         solution="""to drzewo :n
  if :n > 0 [ fd 10 lt 30 drzewo :n - 1 rt 60 drzewo :n - 1 lt 30 bk 10 ]
end
drzewo 2""", expect="""to drzewo :n
  if :n > 0 [ fd 10 lt 30 drzewo :n - 1 rt 60 drzewo :n - 1 lt 30 bk 10 ]
end
drzewo 2""")
]


def fill() -> None:
    register(_T)
