# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-h-konieczny-czy-wystarczajacy
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""wniosk-h-konieczny-czy-wystarczajacy — Wnioskowanie: „jeśli” a „tylko jeśli” (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="wniosk-h-konieczny-czy-wystarczajacy", domain="wnioskowanie",
             level=4, tags=["edge"],
             title="Wnioskowanie: „jeśli” a „tylko jeśli” (H)",
             prompt=(
                 "Zdanie: „Jeśli student zda egzamin, dostanie stypendium”. Student dostał "
                 "stypendium. Kolega wnioskuje: „czyli zdał egzamin”. Czy wniosek wynika? "
                 "A gdyby zdanie brzmiało „Student dostanie stypendium tylko jeśli zda egzamin”?"
             ),
             max_tokens=850,
             evaluator=reject_specific_claim(must_have([
                 ["nie wynika", "nie musi", "błąd", "nieuprawnion"],
                 ["wystarczaj", "wystarczajac"],
                 ["konieczn"],
                 ["afirmacja następnika", "afirmacja nastepnika", "następnik", "nastepnik",
                  "poprzednik"],
                 ["kontrapozycj", "odwrócen", "odwrocen"],
             ]), [r"to jest kontrapozycja pierwszej\s+wersji"]),
             solution=(
                 "Wniosek NIE WYNIka z pierwszego zdania: „jeśli P, to Q” mówi tylko, że zdanie "
                 "egzaminu jest warunkiem WYSTARCZAJĄCYM stypendium — gwarantuje stypendium, ale "
                 "go nie wymaga. Stypendium może zależeć od średniej, konkursu albo decyzji "
                 "rektora, więc afirmacja NASTĘPNIKA („ma Q”) nie uprawnia do twierdzenia "
                 "POPRZEDNIKA („ma P”). To błąd nazywany afirmacją następnika. Uprawnione "
                 "przekształcenia to KONTRAPOZYCJA („nie ma stypendium → nie zdał”) albo tryb "
                 "odrywania („zdał → ma stypendium”). Druga wersja zdania zmienia wszystko: "
                 "„stypendium tylko jeśli zda egzamin” znaczy „jeśli stypendium, to egzamin”, "
                 "czyli zdanie egzaminu jest warunkiem KONIECZNYM. Wtedy z faktu stypendium "
                 "poprawnie wynika, że egzamin został zdany — nowe zdanie jest odwrotnością "
                 "pierwszego, nie jego kontrapozycją. Różnica jednego słowa odwraca kierunek implikacji; w praktyce to "
                 "najczęstsze źródło błędów w regulaminach i umowach."
             ),
             expect="""Nie wynika — to afirmacja następnika. „Tylko jeśli” odwraca warunek: wtedy zdanie egzaminu jest konieczne.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wystarczaj, wystarczajac, kontrapozycj, odwrócen, odwrocen.""")
]


def fill() -> None:
    register(_T)
