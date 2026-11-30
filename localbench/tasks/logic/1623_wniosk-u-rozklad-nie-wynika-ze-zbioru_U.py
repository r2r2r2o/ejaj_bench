# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-u-rozklad-nie-wynika-ze-zbioru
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
"""wniosk-u-rozklad-nie-wynika-ze-zbioru — Wnioskowanie: suma własności nie daje własności sumy (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wniosk-u-rozklad-nie-wynika-ze-zbioru", domain="wnioskowanie", level=6,
             tags=["edge"],
             title="Wnioskowanie: suma własności nie daje własności sumy (U)",
             prompt=(
                 "Wiadomo, że relacja R jest przechodnia, a relacja S też jest przechodnia. "
                 "Student wnioskuje: „więc relacja R ∪ S jest przechodnia”. Podaj kontrprzykład "
                 "albo dowód — i wyjaśnij, dlaczego intuicja tu zawodzi."
             ),
             max_tokens=1200,
             evaluator=must_have([
                 ["nie jest przechodni", "nie jest przechodnia", "nie musi być przechodni",
                  "nie musi byc przechodni", "nie wynika", "kontrprzykład", "kontrprzyklad"],
                 ["(a, b)", "(b, c)", "(a, c)", "a → b", "a r b", "aRb", "para"],
                 ["sklejenie", "sklejenia", "sklej", "złożenie", "zlozenie", "różnych relacji",
                  "roznych relacji", "nowe ścieżki", "nowe sciezki"],
                 ["suma", "∪", "unia", "unia", "alternatyw"],
                 ["nie ma", "nie zawiera", "brakuje", "(a, c) nie występuje", "nie występuje",
                  "nie wystepuje", "nie ma pary"],
             ]),
             solution=(
                 "Twierdzenie NIE WYNIKA — suma dwóch relacji przechodnich nie MUSI BYĆ "
                 "PRZECHODNIA. KONTRPRZYKŁAD: `R = {(a, b)}`, `S = {(b, c)}` na zbiorze `{a, b, c}`. "
                 "Każda z relacji z osobna jest przechodnia (nie ma w niej pary, która wymuszałaby "
                 "trzecią — przechodniość jest spełniona pusto). W SUMIE `R ∪ S = {(a, b), (b, c)}` "
                 "mamy `(a, b)` i `(b, c)`, więc przechodniość wymaga pary `(a, c)` — a tej w "
                 "sumie NIE MA. Intuicja zawodzi, bo przechodniość to warunek o KAŻDEJ parze "
                 "kroków w JEDNEJ relacji; sklejenie dwóch relacji tworzy NOWE ŚCIEŻKI `a → b → c`, "
                 "których żadna relacja osobno nie zawierała. Formalnie: przechodniość nie jest "
                 "zachowana przez sumę (ani przez różnicę), ale jest zachowana przez PRZECIĘCIE. "
                 "Złożenie dwóch różnych relacji przechodnich nie musi być przechodnie. "
                 "To ten sam typ błędu co „suma funkcji "
                 "ciągłych jest ciągła, więc wszystko jest zachowane” — własność trzeba sprawdzić "
                 "dla operacji, nie założyć."
             ),
             expect="""Nie wynika — kontrprzykład R={(a,b)}, S={(b,c)}, suma bez (a,c); sklejenie tworzy nowe ścieżki; suma nie zachowuje przechodniości.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: (a, b), (b, c), (a, c), a → b, a r b, aRb, para, nie ma, nie zawiera, brakuje, (a, c) nie występuje, nie występuje, nie wystepuje, nie ma pary.""")
]


def fill() -> None:
    register(_T)
