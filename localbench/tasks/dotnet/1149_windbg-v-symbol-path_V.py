# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=windbg-v-symbol-path
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""windbg-v-symbol-path — WinDbg: stos bez nazw funkcji (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='windbg-v-symbol-path', domain='windbg',
             level=5,
             tags=['statyczna'],
             title='WinDbg: stos bez nazw funkcji (V)',
             prompt='Debugger pokazuje adresy zamiast nazw funkcji, choć symbole są opublikowane. Co jest przyczyną i jak to sprawdzić?',
             max_tokens=950,
             evaluator=must_have([
                 ['symbol', 'symbole'],
                 ['ścieżk', 'sciezk', 'path', 'pobierz', 'cache'],
                 ['wersj', 'niezgodn', 'nie pasuj', 'build'],
                 ['lr', 'rejestr', 'stos', 'inspekcj'],
             ]),
             solution='Brak NAZW funkcji to prawie zawsze problem ze ŚCIEŻKĄ symboli albo ich zgodnością z binariem. Debugger musi mieć ustawioną ścieżkę (np. serwer symboli i lokalny CACHE), a binaria muszą odpowiadać dokładnie tej WERSJI, dla której symbole opublikowano — inny BUILD i symbole są odrzucane. Drugi częsty powód: adresy na stosie nie są rozpoznane, bo wątek nie ma poprawnego kontekstu albo jest to stos wywołań w innym module. Diagnostyka: sprawdzić komunikat o ładowaniu symboli, wymusić ponowne wczytanie (reload) i porównać znacznik wersji binariów. Do ręcznego odczytu stosu używa się REJESTRÓW i wskaźników stosu (np. polecenia inspekcji stosu po adresach), ale bez symboli odczyt jest tylko zgadywaniem.',
             expect="""Brak NAZW funkcji to prawie zawsze problem ze ŚCIEŻKĄ symboli albo ich zgodnością z binariem.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wersj, niezgodn, nie pasuj, build, lr, rejestr, stos, inspekcj.""")
]


def fill() -> None:
    register(_T)
