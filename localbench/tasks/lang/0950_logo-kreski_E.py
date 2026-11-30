# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logo-kreski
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
"""logo-kreski — Logo: linia przerywana (penup)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import math
from localbench.logo import discontinuities, path_closed, run_logo
import re

def _extract_logo(text: str) -> str:
    """Wyciąga kod Logo z odpowiedzi: blok ```logo / ```text / ``` — albo cały tekst."""
    import re

    body = text or ""
    blocks = re.findall(r"```[a-zA-Z0-9_+-]*\s*\n(.*?)```", body, flags=re.S)
    if blocks:
        return blocks[0]
    return body

def _turns(result: dict) -> list[float]:
    segs = result.get("segments") or []
    out: list[float] = []
    for a, b in zip(segs, segs[1:]):
        v1 = (a[1][0] - a[0][0], a[1][1] - a[0][1])
        v2 = (b[1][0] - b[0][0], b[1][1] - b[0][1])
        n1, n2 = math.hypot(*v1), math.hypot(*v2)
        if n1 < 1e-9 or n2 < 1e-9:
            continue
        cosang = max(-1.0, min(1.0, (v1[0] * v2[0] + v1[1] * v2[1]) / (n1 * n2)))
        out.append(math.degrees(math.acos(cosang)))
    return out

def logo_eval(kind: str, **params):
    """Evaluator: uruchamia kod Logo z odpowiedzi i sprawdza geometrię."""

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        src = _extract_logo(text)
        if not src.strip():
            return 0.0, "brak kodu Logo w odpowiedzi"
        if re_search_refusal(src):
            return 0.0, "odmowa odpowiedzi"
        if kind == "proc":
            # F0450: wymagana jest NAZWANA definicja i JAWNE wywołanie z parametrem
            # 50 — nie doklejamy już brakującego wywołania ani nie premiujemy
            # gołej geometrii narysowanej bez procedury.
            import re as _re

            _proc = params["proc"]
            _def = _re.search(r"to\s+" + _proc + r"\b(.*?)end\b", src, _re.S | _re.I)
            if not _def:
                return 0.0, f"brak definicji procedury `{_proc}` (to {_proc} ... end)"
            _arg = params.get("args", [50])[0]
            if not _re.search(r"^\s*" + _proc + r"\s+" + str(_arg) + r"\b", src, _re.M | _re.I):
                return 0.0, f"brak jawnego wywołania `{_proc} {_arg}`"
            result = run_logo(src)
        else:
            result = run_logo(src)
        if not result["ok"]:
            return 0.0, f"błąd wykonania Logo: {result['error']}"
        segs = result["segments"]
        lengths = result["lengths"]
        if not segs:
            return 0.0, "program nie narysował żadnego odcinka"

        if kind in ("polygon", "proc"):
            n = params["n"]
            side = params.get("side", 100.0)
            if len(segs) != n:
                return 0.0, f"narysowano {len(segs)} odcinków, oczekiwano {n}"
            if not path_closed(result, tol=1e-6):
                return 0.0, "figura nie jest domknięta (koniec nie wraca do początku)"
            # F0448: ciągłość ścieżki — koniec odcinka i musi być początkiem odcinka
            # i+1 (cyklicznie). Samo domknięcie końcówek + kąty między niepołączonymi
            # wektorami przepuszczało rozłączone „wielokąty” (przesunięty bok).
            # Pentagram też jest ciągłą łamaną, więc warunek go nie wyklucza.
            _ctol = 1e-6 * max(1.0, side)
            for i in range(n):
                _a_end = segs[i][1]
                _b_start = segs[(i + 1) % n][0]
                if math.hypot(_b_start[0] - _a_end[0], _b_start[1] - _a_end[1]) > _ctol:
                    return 0.0, (f"przerwa w ścieżce między odcinkiem {i + 1} "
                                 f"a {(i + 1) % n + 1} (wielokąt musi być ciągły)")
            wrong = [round(v, 2) for v in lengths if abs(v - side) > 1e-6 * max(1.0, side)]
            if wrong:
                return 0.0, f"złe długości boków: {wrong[:4]} (oczekiwano {side:g})"
            if n >= 3:
                want_turn = params.get("turn", 360.0 / n)
                bad_turns = [round(t, 2) for t in _turns(result) if abs(t - want_turn) > 1e-3]
                if bad_turns:
                    return 0.0, f"złe kąty między bokami: {bad_turns[:4]} (oczekiwano {want_turn:.1f}°)"
            if kind == "proc":
                # F0450: procedura musi być sparametryzowana — sama definicja
                # wywołana z inną wartością (30) też ma dać kwadrat.
                _probe = _def.group(0) + f"\n{_proc} 30\n"
                _r2 = run_logo(_probe)
                _s2 = _r2.get("segments") or []
                _l2 = _r2.get("lengths") or []
                if not (_r2["ok"] and len(_s2) == n and path_closed(_r2, tol=1e-6)
                        and all(abs(v - 30) < 1e-6 * 30 for v in _l2)):
                    return 0.0, (f"procedura `{_proc}` nie rysuje kwadratu dla innego "
                                 f"parametru ({_proc} 30) — bok musi zależeć od :n")
            return 1.0, f"poprawnie: {n} odcinków po {side:g}, figura domknięta"

        if kind == "dashes":
            n = params["n"]
            length = params["length"]
            spacing = params.get("spacing", 50.0)
            if len(segs) != n:
                return 0.0, f"narysowano {len(segs)} odcinków, oczekiwano {n}"
            bad = [round(v, 2) for v in lengths if abs(v - length) > 1e-6]
            if bad:
                return 0.0, f"złe długości kresek: {bad[:4]} (oczekiwano {length:g})"
            gaps = discontinuities(result)
            if gaps != n - 1:
                return 0.0, f"odcinki nie są rozdzielone: przerw {gaps}, oczekiwano {n - 1}"
            # F0449: sam licznik/długości/przerwy przepuszczały kreski N/E/S/W
            # o złym rozstawie. Wymagamy: poziome, wspólna linia, odstęp 50
            # między początkami kolejnych kresek (geometria rysunku, nie kolejność).
            _dtol = 1e-6
            if any(abs(b[1] - a[1]) > _dtol for a, b in segs):
                return 0.0, "kreski muszą być poziome"
            _ys = [a[1] for a, _ in segs]
            if max(_ys) - min(_ys) > _dtol:
                return 0.0, "kreski muszą leżeć na wspólnej linii"
            _starts = sorted(a[0] for a, _ in segs)
            _gaps_x = [round(_starts[i + 1] - _starts[i], 2) for i in range(n - 1)]
            if any(abs(g - spacing) > _dtol for g in _gaps_x):
                return 0.0, (f"zły odstęp między początkami kresek: {_gaps_x} "
                             f"(oczekiwano {spacing:g})")
            return 1.0, f"poprawnie: {n} kresek po {length:g}, {gaps} przerw"

        return 0.0, "nieznany typ oceny"

    return _ev

def re_search_refusal(text: str) -> bool:
    import re

    return bool(re.search(r"nie wiem|nie potrafi|nie umiem", text or "", re.I))

_T: list[Task] = [
    Task(key="logo-kreski", domain="logo", level=2, lang="pl",
         title="Logo: linia przerywana (penup)",
         prompt=("Napisz program Logo, który narysuje 4 poziome kreski długości 10, każda przesunięta "
                 "o 50 w prawo (między kreskami żółw nie rysuje — użyj `pu`/`pd`). Zwróć kod w ```logo."),
         max_tokens=500,
         evaluator=logo_eval("dashes", n=4, length=10, spacing=50),
         # F0449: stary wzorzec rysował kreski N/E/S/W (start na północ + rt 90
         # w każdej iteracji). Poprawnie: skręt na wschód, potem 4× (kreska 10,
         # skok 40) — początki co 50 na wspólnej poziomej linii.
         solution="rt 90 repeat 4 [ pd fd 10 pu fd 40 ]", expect="""rt 90 repeat 4 [ pd fd 10 pu fd 40 ]""")
]


def fill() -> None:
    register(_T)
