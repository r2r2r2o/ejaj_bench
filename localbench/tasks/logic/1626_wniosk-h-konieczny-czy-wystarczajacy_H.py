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

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


def _implication_direction(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).lower()
    conflict = re.search(r'\bto jest kontrapozycja pierwszej wersji\b|\bdrug\w+ wersj\w+[^.;\n]{0,30}\bnie (?:wynika|pozwala|uprawnia)\b', body)
    first = re.search(r'\b(?:nie wynika z pierwsz\w*|pierwsz\w*[^.;\n]{0,35}\bnie(?: wynika|(?=\s*[.!?]))|'
                      r'nie w pierwszym)\b', body)
    second = re.search(r'\b(?:tak w drugim|drug\w*(?:\s+(?:zdani\w*|wersj\w*))?[ \t]*:\s*(?:tak|wynika)|'
                       r'wtedy\s+(?:wniosek\s+|z faktu stypendium (?:poprawnie )?)?wynika)\b', body)
    scope = re.split(r'\b(?:gdyby|drug(?:a|ie|iej))\b', body, maxsplit=1)
    initial, changed = scope if len(scope) == 2 else (body, '')
    arrow = r'\s*(?:→|->|⇒)\s*'
    first_reason = re.search(
        rf'\b(?:(?<!nie\s)wystarcz\w*|afirmacj\w*\s+nastepnik\w*|(?:dostal\w*|dostac|otrzym\w*)'
        rf'[^.;\n]{{0,35}}\bz innego powodu|zdal\w*{arrow}stypendium)\b', initial,
    )
    second_reason = re.search(
        rf'\b(?:(?<!nie\s)(?<!nie jest\s)konieczn\w*|musial\w*\s+zdac|stypendium{arrow}zdal\w*)\b', changed,
    )
    explicit_reversal = re.search(rf'\bstypendium{arrow}zdal\w*\b', initial) or re.search(
        rf'\bzdal\w*{arrow}stypendium\b', changed,
    )
    exam = re.search(r'\b([a-z]) (?:oznacza|to) zdanie egzaminu\b', body)
    stipend = re.search(r'\b([a-z]) (?:(?:oznacza|to) )?stypendium\b', body)
    parts = re.split(r'\bdrug(?:a|iej)\b', body, maxsplit=1)
    symbolic = reversed_rule = False
    if exam and stipend and exam[1] != stipend[1] and len(parts) == 2:
        forward = rf'\b{exam[1]}{arrow}{stipend[1]}\b'
        reverse = rf'\b{stipend[1]}{arrow}{exam[1]}\b'
        symbolic = bool(re.search(forward, parts[0]) and re.search(reverse, parts[1]))
        reversed_rule = bool(re.search(reverse, parts[0]) or re.search(forward, parts[1]))
    if conflict or reversed_rule or explicit_reversal:
        return 0.0, 'odwrócenie kierunku implikacji'
    if first and second and (symbolic or (first_reason and second_reason)):
        return 1.0, 'poprawne oba kierunki wnioskowania'
    score = 0.5 if (first and first_reason) or (second and second_reason) else 0.0
    return score, 'brak dwóch spójnie uzasadnionych werdyktów'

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
             evaluator=_implication_direction,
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
