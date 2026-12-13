# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-v-z-falszu-wynika-wszystko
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""wniosk-v-z-falszu-wynika-wszystko — Wnioskowanie: z fałszywego założenia wynika każde zdanie (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_ONLY = r'\b(?:tylko|wylacznie|jedynie|w jednym przypadku|w jedynym przypadku)\b'
_ANTECEDENT = r'poprzedni\w*|przeslank\w*|zalozeni\w*|\bp\b|lew\w* stron\w*'
_CONSEQUENT = r'nastepni\w*|\bq\b|wniosek|wniosk\w*|konkluz\w*|praw\w* stron\w*'
_FALSE_ANTECEDENT = (
    r'(?:(?:' + _ANTECEDENT + r')[^.;\n]{0,40}\bfalsz\w*|\bfalszyw\w*\s+(?:' + _ANTECEDENT + r'))'
    r'[^.;\n]{0,90}\b(?:implikacj\w*|zdanie|calosc|cale|calość|ono|p\s*(?:->|→)\s*q)[^.;\n]{0,30}\bprawd\w*'
    r'|\b(?:falsz|f|0)\s*(?:->|→|⇒)\s*(?:prawda|falsz|cokolwiek|p|f|0|1|q)\s*(?:=|daje|jest)\s*(?:prawd\w*|p|1)\b'
)
_WRONG_TRUTH = (
    r'(?:\bzdanie|\bimplikacja|\bono)\s+(?:to\s+)?jest\s+falszyw\w*\b(?!\s+(?:tylko|wylacznie|jedynie|wtedy|gdy))'
    r'|\bprawdziw\w*\s+(?:tylko|wylacznie|jedynie)\b[^.;\n]{0,30}\b(?:oba|obydwa|gdy\s+(?:poprzednik|p)\s+jest\s+prawdziw)'
    r'|\bsluchacz\w*\s+ma\s+racj\w*'
)
_USELESS = (
    r'\bprawd\w*\s+pust\w*|\bpust\w*\s+prawd\w*|\bpusto\b|vacuous\w*|trywialn\w*\s+prawd\w*'
    r'|(?:nic nie mowi|nie mowi nic|niczego nie mowi|nie mowi niczego)\s+o\b'
    r'|\bnie\s+(?:niesie|daje|przekazuje|dostarcza|zawiera)\w*\s+(?:zadnej\s+)?(?:informacj|wiedz|tresc)\w*'
    r'|(?:\bnie\b|\bbrak\w*|\bbez\b)[^.;\n]{0,40}(?:zwiazk|przyczyn|wynikani|relewan|tresciow)\w*'
    r'|\bz\s+falszu\s+wynika\s+(?:wszystko|cokolwiek|kazde)|ex falso|bezuzyteczn\w*'
)


def _clauses(text: str) -> list[str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    return [part for part in re.split(r'[;\n!?]|\.(?=\s|$)', body) if part.strip()]


def _vacuous_truth(text: str, _ref: str = '') -> tuple[float, str]:
    """Dwie części: dlaczego zdanie jest prawdziwe i jak to pogodzić z brakiem treści.

    Pierwsza wymaga warunku prawdziwości implikacji (fałszywa tylko przy prawdziwym
    poprzedniku i fałszywym następniku) albo jawnego wniosku z fałszywego poprzednika;
    twierdzenie, że zdanie jest fałszywe, ją zeruje. Druga wymaga wyjaśnienia, że to
    prawda pusta lub że implikacja nie wymaga związku treściowego i nic nie mówi o świecie.
    """
    clauses = _clauses(text)
    condition = any(re.search(_ONLY, c) and re.search(r'\bfalszyw\w*|\bfalsz\b', c) and re.search(_ANTECEDENT, c)
                    and re.search(_CONSEQUENT, c) and re.search(r'\bprawdziw\w*', c) for c in clauses)
    derived = any(re.search(_FALSE_ANTECEDENT, c) for c in clauses)
    wrong = any(re.search(_WRONG_TRUTH, c) for c in clauses)
    truth = (condition or derived) and not wrong
    useless = any(re.search(_USELESS, c) for c in clauses)
    return (truth + useless) / 2, (f"prawdziwość={'ok' if truth else 'NIE'}"
                                   f"{' (sprzeczne twierdzenie)' if wrong else ''} | "
                                   f"brak treści={'ok' if useless else 'NIE'}")


_T: list[Task] = [
    Task(key="wniosk-v-z-falszu-wynika-wszystko", domain="wnioskowanie",
             level=5,
             title="Wnioskowanie: z fałszywego założenia wynika każde zdanie (V)",
             prompt=(
                 "Ktoś dowodzi: „Jeśli 2 + 2 = 5, to jestem królem”. Słuchacz oburza się, że to "
                 "bezsens. Wyjaśnij, dlaczego w logice klasycznej to zdanie jest PRAWDZIWE, "
                 "i jak to pogodzić z tym, że nie mówi nic użytecznego."
             ),
             max_tokens=900,
             evaluator=_vacuous_truth,
             solution=(
                 "W logice klasycznej IMPLIKACJA „p → q” jest fałszywa tylko w jednym przypadku: "
                 "gdy poprzednik jest PRAWDZIWY, a następnik FAŁSZYWY. Skoro „2 + 2 = 5” jest "
                 "FAŁSZEM, implikacja jest PRAWDZIWA niezależnie od tego, co stoi po prawej — "
                 "tak mówi TABELA WARTOŚCI logicznych, gdzie wiersz „fałsz → fałsz” daje "
                 "prawdę i „fałsz → prawda” też daje prawdę. Taką prawdę nazywa się PUSTĄ "
                 "(vacuously true): zdanie jest prawdziwe Z DEFINICJI, bo nie ma sytuacji, w "
                 "której mogłoby zawieść. To nie jest sztuczka — bez tej konwencji reguła "
                 "odrywania i cała matematyka przestałyby działać (np. twierdzenia o liczbach, "
                 "które nie istnieją, są prawdziwe w ten sposób). Praktyczna różnica: zdanie "
                 "jest prawdziwe jako implikacja, ale BEZUŻYTECZNE jako informacja — nic nie "
                 "mówi o świecie, bo jego założenie nigdy nie zachodzi. W sporze codziennym "
                 "ludzie używają implikacji w sensie przyczynowym („jeśli A, to Z POWODU A”), a "
                 "logika operuje tylko na prawdziwości — stąd nieporozumienie. Wniosek: z "
                 "FAŁSZYWEGO założenia wynika wszystko, więc dowód oparty na fałszywym "
                 "poprzedniku niczego nie dowodzi, choć formalnie jest poprawny."
             ),
             expect="""Implikacja z fałszywym poprzednikiem jest zawsze prawdziwa (pusta prawda) — tabela wartości, wiersze 0→0 i 0→1.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: pusty, vacuously, w sposób próżny, z definicji.""")
]


def fill() -> None:
    register(_T)
