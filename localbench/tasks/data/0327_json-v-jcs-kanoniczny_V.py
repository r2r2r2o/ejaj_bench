# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-v-jcs-kanoniczny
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""json-v-jcs-kanoniczny — Kanoniczna postać JSON i sumy kontrolne

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="json-v-jcs-kanoniczny", domain="json", level=5,
             title="Kanoniczna postać JSON i sumy kontrolne",
             prompt=(
                 "Dwie usługi liczą skrót tego samego dokumentu i wychodzą im różne wyniki. "
                 "Wyjaśnij przyczyny i podaj zasady, które trzeba narzucić przed liczeniem."
             ),
             max_tokens=1150,
             # F0482: JCS (RFC 8785) NIE normalizuje NFC — stringi Unicode są
             # zachowane; sortowanie surowych nazw po jednostkach kodu UTF-16.
             evaluator=reject_specific_claim(must_have([
                 ["sortowan", "kolejność kluczy", "leksykograf", "utf-16", "utf16",
                  "code unit", "jednostk kodu"],
                 ["spacj", "białe znaki", "whitespace", "minifikacj"],
                 ["reprezentacj liczby", "1.0", "eksponent", "liczb"],
                 ["unicode", "escapowan", "zachowan", "bez normalizacji"],
                 ["rfc 8785", "jcs", "kanoniczn", "canonicalizacj"],
             ]), ["stosuje normalizacj\\w* nfc", "wymaga normalizacji nfc",
                   "wymaga nfc", "normalizuje do nfc", "normalizacja nfc jest czescia"]),
             solution=(
                 "Skrót zależy od bajtów, a te różnią się na cztery sposoby. Po pierwsze kolejność "
                 "kluczy — trzeba narzucić sortowanie: JCS sortuje surowe nazwy właściwości po "
                 "jednostkach kodu UTF-16 (code units), nie po punktach kodowych ani po "
                 "zmodyfikowanych formach. Po drugie spacje i białe znaki — dokument musi być "
                 "zminifikowany. Po trzecie reprezentacja liczby: 1, 1.0 i 1e0 to ten sam obiekt, "
                 "a różne bajty. Po czwarte unicode i escapowanie — czy znak idzie surowy, czy "
                 "jako sekwencja u; JCS nie stosuje normalizacji NFC, stringi są ZACHOWANE, więc "
                 "dwa kanonicznie równoważne stringi to różne wejścia skrótu. Wszystko to "
                 "normuje kanoniczna postać z RFC 8785 (JCS) albo własna, spisana reguła."
             ),
             expect="Sortowanie kluczy, minifikacja, normalizacja liczb i unicode; RFC 8785.")
]


def fill() -> None:
    register(_T)
