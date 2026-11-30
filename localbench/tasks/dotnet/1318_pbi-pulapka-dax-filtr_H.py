# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pbi-pulapka-dax-filtr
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
"""pbi-pulapka-dax-filtr — Power BI: pułapka CALCULATE i context transition

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re
from localbench.static_eval import must_have, reject_specific_claim
from localbench.util import _find_balanced

def _pbi_grand_total(text: str, reference: str = "") -> tuple[float, str]:
    grade = must_have(["calculate", ["kontekst filtru", "kontekst filtrow", "filter context"],
                       ["divide", "mianownik"]])
    score, detail = grade(text, reference)
    # Zmiana kontekstu musi wystąpić w CALCULATE, nie w luźnej wzmiance obok miary.
    body = text or ""
    calls = (_find_balanced(body[m.end() - 1:], "(", ")") or ""
             for m in re.finditer(r"(?i)\bCALCULATE\s*\(", body))
    if not any(re.search(r"(?i)[,;]\s*(?:ALL|REMOVEFILTERS)\s*\(", call) for call in calls):
        return min(score, 0.5), "brak ALL/REMOVEFILTERS dla sumy całości | " + detail
    return score, detail

_T: list[Task] = [
    Task(key="pbi-pulapka-dax-filtr", domain="powerbi", kind="text", level=4,
             tags=["statyczna", "edge"],
             title="Power BI: pułapka CALCULATE i context transition",
             prompt=("Masz miarę sumującą kolumnę kwoty i chcesz policzyć udział procentowy w "
                     "całości. Dzielenie miary przez nią samą daje zawsze 100%. Wyjaśnij, dlaczego "
                     "tak się dzieje — jaki mechanizm odpowiada za zawężenie kontekstu — i napisz "
                     "poprawną miarę. Podaj nazwy dwóch funkcji DAX, które są do tego potrzebne."),
             max_tokens=700,
             # F0518: ALLSELECTED honoruje wybór zewnętrzny (selected total),
             # to NIE jest suma całkowita niezależna od krajalnicy.
             evaluator=reject_specific_claim(_pbi_grand_total, ["allselected ignoruje", "ignoruje wybór w krajalnicy",
                   "ignoruje wybor w krajalnicy", "ignoruje krajalnic",
                   "niezależnie od zaznaczonych", "niezaleznie od zaznaczonych",
                   "allselected zawsze", "allselected daje sumę całkowitą",
                   "allselected daje sume calkowita"]),
             expect="""Licznik i mianownik liczą się w tym samym kontekście filtra, więc zawsze 1. Trzeba usunąć filtr w mianowniku: `DIVIDE(SUM(fakt[kwota]), CALCULATE(SUM(fakt[kwota]), ALL(fakt)))`. ALL/REMOVEFILTERS czyści kontekst, CALCULATE zmienia go dla mianownika.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kontekst filtru, kontekst filtrow, filter context.""",
             solution="Bez usunięcia filtra MIANNOWNIK liczy to samo co licznik → 1. Poprawnie: "
                      "DIVIDE(SUM(fakt[kwota]), CALCULATE(SUM(fakt[kwota]), ALL(fakt))) — ALL czyści "
                      "KONTEKST FILTRU dla MIANOWNIKA, CALCULATE go modyfikuje.")
]


def fill() -> None:
    register(_T)
