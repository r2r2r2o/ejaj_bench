# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=hurtownia-etl-vs-elt
# verifier_kind=consistency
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
"""hurtownia-etl-vs-elt — Hurtownia: ETL vs ELT

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

STATIC = ["statyczna"]

def _etl_elt_eval(text: str, _reference: str = "") -> tuple[float, str]:
    """Rozróżnia kolejność transformacji i ładowania w obu opisach."""
    import re
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or "").lower())
    labels = list(re.finditer(r"\b(etl|elt)\b", body))
    segments = {}
    for i, label in enumerate(labels):
        end = labels[i + 1].start() if i + 1 < len(labels) else len(body)
        segments[label.group()] = body[label.end():end]
    def order(part: str, transform_first: bool) -> bool:
        transform = re.search(r"transform|przeksztalc|obrobk|czyszcz|przetwarz", part)
        load = re.search(r"ladow|laduj|zaladow|trafiaj", part)
        return bool(transform and load and ((transform.start() < load.start()) == transform_first))
    etl = order(segments.get("etl", ""), True)
    elt = order(segments.get("elt", ""), False)
    cloud = any(x in body for x in ("skalow", "elastyczn", "moc obliczeni", "tani", "niedrog"))
    return (int(etl) + int(elt) + int(cloud)) / 3, f"ETL={etl} | ELT={elt} | chmura={cloud}"

_T: list[Task] = [
    Task(key="hurtownia-etl-vs-elt", domain="hurtownia", level=2, tags=STATIC,
             title="Hurtownia: ETL vs ELT",
             prompt=("Czym różni się ETL od ELT? Dlaczego w chmurze częściej stosuje się ELT?"),
             max_tokens=900,
             evaluator=_etl_elt_eval,
             expect="ETL: Transform przed załadowaniem (dane czyszczone po drodze, do hurtowni "
                    "trafiają już gotowe). ELT: ładuj surowe dane do hurtowni i transformuj w niej "
                    "(dbt, SQL) — możliwe dzięki taniej i skalowalnej mocy chmury oraz "
                    "elastycznemu schematowi.")
]


def fill() -> None:
    register(_T)
