# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-u-paradoks-ktory-nie-jest-paradoksem
# verifier_kind=rubric_judge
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""rozum-u-paradoks-ktory-nie-jest-paradoksem — Rozumowanie: założenie, którego nikt nie sprawdził (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

# Zaprzeczenie w tym samym członie zdania tuż przed terminem („nie leży w założeniu”, „ani doborze”).
_NEG = re.compile(r'\b(?:nie|ani|bez)\b[^.,;:!?\n]{0,25}$')
_LOCATION = re.compile(r'\b(?:zalozen\w*|przeslan\w*|punkt\w*\s+wyjscia|dan\w*\s+wejsciow\w*)')
_FAULT = re.compile(r'\b(?:blad\w*|bled\w*|problem\w*|slab\w*|luk\w*|wad\w*|lezy|tkwi)\b')
_CALC = re.compile(r'\b(?:blad|problem)\w*\s+(?:jest\s+|lezy\s+)?(?:w\s+)?(?:rachunk|oblicze|arytmetyk|arytmetyczn)\w*')
_TYPE = re.compile(r'\bdobor\w*\s+prob\w*|\bobciazen\w*\s+(?:prob|selekc|dobor)\w*|\bobciazon\w*\s+prob\w*|'
                   r'\bselection bias|\bsampling bias|\bselekcj\w*|\bniereprezentatywn\w*|\buogolnien\w*|'
                   r'\bgeneralizacj\w*|\bekstrapolacj\w*|\bblad\w*\s+(?:probkowania|losowania|proby)')
_NOT_REPRESENTATIVE = re.compile(r'\bnie\s+(?:jest\s+|sa\s+)?reprezentatywn\w*|\bnie\s+reprezentuj\w*')
_TYPE_CUE = re.compile(r'\btyp\w*|\brodzaj\w*|\bblad\w*|\bbias\b|\bnazyw\w*|\bczyli\b|\bklasyczn\w*')
_FIX_CUE = re.compile(r'\b(?:napraw\w*|poprawk\w*|rozwiazan\w*|nalezy|trzeba|powinn\w*|zmierz\w*|zebrac|'
                      r'zbierz\w*|mierz\w*|uzupelni\w*|pomiar\w*)')
_SCOPE = re.compile(r'\bcal\w*\s+(?:dob|dzien|dnia)\w*|\bcalodobow\w*|\b24\s*h\b|\bwszystki\w*\s+(?:godzin|por)\w*|'
                    r'\brozn\w*\s+(?:godzin|por)\w*|\bpoza\s+(?:godzinami|9)|\bwieczor\w*|\bnoc\w*|\bszczyt\w*|'
                    r'\bwaz\w*[^.;]{0,30}\bruch\w*|\breprezentatywn\w*\s+prob\w*|\blosow\w*')
_GENERAL = re.compile(r'\bkazd\w*|\bzawsze\b|\bprocedur\w*|\bregul\w*|\bchecklist\w*|\bw\s+przyszlosci|'
                      r'\bna\s+przyszlosc|\bogolnie\b|\bnie\s+tylko\b|\bkolejn\w*\s+wniosk\w*|\bpodobn\w*|'
                      r'\bproces\w*|\bnie\s+jednorazow\w*|\bstandard\w*|\bzadn\w*\s+wniosk\w*')
_CHECK = re.compile(r'\bzalozen\w*|\bprzeslank\w*|\bweryfik\w*|\bsprawdz\w*|\bzrodl\w*|\breprezentatywn\w*|'
                    r'\bpopulacj\w*|\bfalsyfik\w*|\bobal\w*|\bprob(?:y|e|a|ie|ach|ami|ek|ki)?\b|\bdanych\b|'
                    r'\bpomiar\w*|\bokres\w*\s+pomiar\w*')
# Niepoparte twierdzenie o kierunku zmiany (z dotychczasowej kontroli `sampling`).
_DIRECTION = re.compile(r'\bznan\w*\s+(?:jest\s+)?kierun\w*[^.;\n]{0,90}wieczor\w*[^.;\n]{0,60}sredni\w*\s+rosn\w*')


def _asserted(pattern: re.Pattern, sentence: str) -> bool:
    return any(not _NEG.search(sentence[max(0, m.start() - 30):m.start()]) for m in pattern.finditer(sentence))


def _sampling_assumption(text: str, _ref: str = '') -> tuple[float, str]:
    """Cztery części po 0,25: błąd w założeniu (nie w rachunku), typ błędu (dobór próby /
    uogólnienie), naprawa tego wniosku (pomiary z całej doby) i naprawa ogólna (weryfikacja założeń)."""
    body = fold_diacritics(presentation_text(text)).casefold()
    # Nagłówek zakończony dwukropkiem („Gdzie leży błąd:”) należy do następnej linii.
    body = re.sub(r':[ \t]*\n+', ': ', body)
    sentences = [s for s in re.split(r'(?<=[.!?])\s+|\n+', body) if s.strip()]
    calc = any(_asserted(_CALC, s) for s in sentences)
    parts = {
        'błąd w założeniu': not calc and any(_FAULT.search(s) and _asserted(_LOCATION, s) for s in sentences),
        'typ błędu': any(_TYPE_CUE.search(s) and (_asserted(_TYPE, s) or _NOT_REPRESENTATIVE.search(s))
                         for s in sentences),
        'naprawa wniosku': any(_FIX_CUE.search(s) and _SCOPE.search(s) for s in sentences),
        'naprawa ogólna': any(_GENERAL.search(s) and _CHECK.search(s) for s in sentences),
    }
    score = sum(parts.values()) / 4
    detail = ', '.join(f'{k}: {"tak" if v else "nie"}' for k, v in parts.items())
    if _DIRECTION.search(body):
        return min(score, 0.5), 'niepoparty kierunek zmiany średniej | ' + detail
    return score, detail

_T: list[Task] = [
    Task(key="rozum-u-paradoks-ktory-nie-jest-paradoksem", domain="rozumowanie", level=6,
             tags=["edge"],
             title="Rozumowanie: założenie, którego nikt nie sprawdził (U)",
             prompt=(
                 "Zespół dowodzi, że nowy system będzie szybszy, wychodząc z założenia, że "
                 "„użytkownicy średnio czekają 4 s”. Ktoś zauważa, że 4 s to średnia z pomiarów "
                 "wykonanych tylko w godzinach 9–15. Wskaż, gdzie w tym rozumowaniu leży błąd, "
                 "jaki typ błędu to jest i jak go naprawić — nie tylko w tym jednym wniosku."
             ),
             max_tokens=1100,
             evaluator=_sampling_assumption,
             solution=(
                 "Błąd nie jest w rachunku, tylko w ZAŁOŻENIU, które przyjęto bez sprawdzenia: "
                 "średnia z PRÓBY wziętej tylko z godzin 9–15 nie opisuje całego dnia. To błąd "
                 "DOBORU PRÓBY (obciążenie próby), a wniosek cierpi na UOGÓLNIENIE poza ZAKRES "
                 "danych — ekstrapolację z wąskiego okna na całość. Ma też cechy BŁĘDU "
                 "SYSTEMATYCZNEGO, jeśli okno pomiaru różni się od całej populacji; sam jego wybór "
                 "nie dowodzi jednak, czy i w którą stronę średnia całodzienna się różni. "
                 "Skutek dla decyzji: porównanie „nowy system 3 s vs stary 4 s” może odwrócić się "
                 "w godzinach szczytu. Naprawa nie polega na poprawieniu tej jednej liczby, ale "
                 "na procedurze WERYFIKACJI ZAŁOŻEŃ: przy każdym wniosku wypisać przesłanki, "
                 "sprawdzić, z jakiej POPULACJI pochodzą dane, zebrać pomiary z różnych godzin i "
                 "ważyć je według rzeczywistego ruchu oraz szukać danych, które mogłyby "
                 "wniosek OBALIĆ (fałsyfikacja) — zamiast zbierać potwierdzenia. Reguła: wniosek "
                 "jest tak mocny jak najsłabsze założenie, na którym stoi."
             ),
             expect="Błąd w niezweryfikowanym założeniu; niereprezentatywna próba i uogólnienie poza "
                    "zakres; obciążenie systematyczne; naprawa przez weryfikację/fałsyfikację założeń.")
]


def fill() -> None:
    register(_T)
