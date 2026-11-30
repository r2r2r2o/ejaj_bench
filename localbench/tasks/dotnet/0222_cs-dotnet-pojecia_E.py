# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-dotnet-pojecia
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""cs-dotnet-pojecia — .NET: pojecia

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _eval_cs_pojecia(text: str) -> tuple[float, str]:
    # F0505: każdy kierunek osobno (obie połowy); odwrócenie kontrastu
    # tnie do 0.5. Zdolność (wyliczanie vs drzewo wyrażeń), nie stereotyp.
    import re as _re
    body = (text or "").lower()
    s1 = (("struct" in body and any(k in body for k in ("wartoś", "stos", "value")))
          and (("class" in body or "klas" in body)
               and any(k in body for k in ("referen", "sterta", "heap"))))
    a2 = "ienumerable" in body and any(k in body for k in ("wylicz", "enumer", "iterac",
                                                           "pamięci", "pamieci", "kolekcj"))
    b2 = "iqueryable" in body and any(k in body for k in ("wyraż", "provider", "dostawc",
                                                          "tłumacz", "tlumacz", "sql", "baz"))
    s2 = a2 and b2
    a3 = "valuetask" in body and any(k in body for k in ("alokac", "przydzia", "unik",
                                                         "stos", "lekk", "bez heap"))
    task_solo = _re.search(r"(?<!value)task", body) is not None
    b3 = task_solo and any(k in body for k in ("alok", "heap", "sterta", "referen",
                                               "klas", "cięż", "ciez"))
    s3 = a3 and b3
    # Odwrócenie sprawdzamy w KLAUZULACH (po [,.;:\n]), nie globalnie —
    # dobra odpowiedź wymienia obie strony kontrastu w jednym zdaniu.
    rev = bool(_re.search(
        r"\b(?:struct[^.\n]{0,35}\bzawsze[^.\n]{0,25}\b(?:na stosie|na stercie)|task\s+zawsze\s+alok\w*)",
        body,
    ))
    for kl in _re.split(r"[,.;:\n]", body):
        if "struct" in kl and not any(k in kl for k in ("wartoś", "stos", "value")) \
                and any(k in kl for k in ("referen", "sterta", "heap")):
            rev = True
        if ("class" in kl or "klas" in kl) and not any(k in kl for k in ("referen", "sterta", "heap")) \
                and any(k in kl for k in ("wartoś", "value", "stos")):
            rev = True
        if "ienumerable" in kl and not any(k in kl for k in ("iqueryable", "wylicz", "enumer")) \
                and any(k in kl for k in ("sql", "wyrażen", "drzewo", "provider", "tłumacz", "tlumacz")):
            rev = True
        if "iqueryable" in kl and not any(k in kl for k in ("ienumerable", "wyraż", "provider", "sql", "tłumacz", "tlumacz")) \
                and any(k in kl for k in ("wylicz", "enumer", "in-memory", "in memory", "w pamięci", "w pamieci")):
            rev = True
        if "valuetask" in kl and not any(k in kl for k in ("unik", "bez alok", "lekk", "oszczęd", "oszczed")) \
                and any(k in kl for k in ("alokuje", "przydziela", "cięższ", "ciezsz", "zawsze alok")):
            rev = True
        if _re.search(r"(?<!value)task", kl) and "valuetask" not in kl \
                and not any(k in kl for k in ("alokuje", "przydziela", "cięż", "ciez", "nie unik", "nieunik")) \
                and any(k in kl for k in ("unik", "bez alok", "lżejsz", "lzejsz")):
            rev = True
    score = sum((s1, s2, s3)) / 3
    if rev:
        return min(score, 0.5), "odwrócony kontrast .NET"
    detale = ", ".join(n for n, v in (("struct/class", s1), ("enumerable/queryable", s2),
                                      ("task/valuetask", s3)) if v)
    return score, "kierunki: " + detale

_T: list[Task] = [
    Task(
        key="cs-dotnet-pojecia", domain="csharp", level=2, lang="pl",
        title=".NET: pojecia",
        prompt=(
            "Wyjaśnij jednym zdaniem różnice: (1) `struct` vs `class`, (2) `IEnumerable<T>` vs `IQueryable<T>`, "
            "(3) `Task` vs `ValueTask`. Każda odpowiedź w osobnej linii."
        ),
        max_tokens=450,
        evaluator=lambda text, _r=(""): _eval_cs_pojecia(text),
        expect="""Struct to typ wartościowy (przypisanie kopiuje wartość), a class to typ referencyjny (przypisanie kopiuje odwołanie do obiektu).
IEnumerable pozwala wyliczać elementy, a IQueryable reprezentuje zapytanie jako drzewo wyrażeń, które provider może przetłumaczyć, np. na SQL.
Task jest typem referencyjnym i może być zwrócony z pamięci podręcznej, a ValueTask to typ wartościowy, który może uniknąć alokacji np. przy synchronicznym zakończeniu.""", solution=(
            "Struct to typ wartościowy (przypisanie kopiuje wartość), a class to typ referencyjny "
            "(przypisanie kopiuje odwołanie do obiektu).\n"
            "IEnumerable pozwala wyliczać elementy, a IQueryable reprezentuje zapytanie jako drzewo wyrażeń, "
            "które provider może przetłumaczyć, np. na SQL.\n"
            "Task jest typem referencyjnym i może być zwrócony z pamięci podręcznej, a ValueTask to typ "
            "wartościowy, który może uniknąć alokacji np. przy synchronicznym zakończeniu."
        ),
    )
]


def fill() -> None:
    register(_T)
