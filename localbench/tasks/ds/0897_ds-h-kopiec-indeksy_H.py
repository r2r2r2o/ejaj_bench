# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-h-kopiec-indeksy
# verifier_kind=consistency
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""ds-h-kopiec-indeksy — Struktury: drzewo binarne w tablicy liczy złe dzieci

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ds-h-kopiec-indeksy", domain="struktury_danych", level=4,
             tags=["edge", "statyczna"],
             title="Struktury: drzewo binarne w tablicy liczy złe dzieci",
             prompt=(
                 "Implementacja drzewa trzymanego w płaskiej tablicy działa poprawnie tylko dla "
                 "pierwszego elementu, a dla reszty wybiera złe potomstwo i gubi wartości przy "
                 "przesiewaniu. Wyjaśnij, gdzie powstaje błąd i jak zapisać regułę, żeby nie "
                 "wracał."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["indeks", "numeracj", "pozycj"],
                 ["jeden", "zero", "0", "1", "dwa"],
                 ["dziec", "potomstw", "synowie", "lewy", "prawy"],
                 ["rodzic", "ojciec", "gór", "gor", "wstecz"],
             ]),
             solution=(
                 "Błąd jest w samej NUMERACJI: reguła na INDEKSY dzieci zależy od tego, czy "
                 "korzeń ma numer 1 czy 0. Przy numeracji od JEDEN dzieci to 2i i 2i+1, a "
                 "RODZIC to i/2; przy numeracji od ZERA dzieci to 2i+1 i 2i+2, a RODZIC to "
                 "⌊(i-1)/2⌋, z pominięciem korzenia. Dla indeksu 0 wzory dzieci 2i,2i+1 dają 0,1, "
                 "a 2i+1,2i+2 dają 1,2: nie są równe. Pozorny sukces dla pierwszego "
                 "elementu wymaga diagnozy. Poprawka: wybrać jedną "
                 "konwencję, zapisać ją jako funkcje pomocnicze (lewy, prawy, rodzic) i używać "
                 "tylko ich — wtedy pomyłka nie rozprzestrzenia się po kodzie. Weryfikacja: "
                 "test na drzewie o kilku poziomach i sprawdzenie, że każdy element poza "
                 "korzeniem jest dzieckiem dokładnie jednego rodzica."
             ),
             expect="""Mieszanie numeracji od 0 i od 1; dzieci 2i/2i+1 przy korzeniu 1, 2i+1/2i+2 przy 0; wybrać jedną i używać funkcji pomocniczych.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: rodzic, ojciec, gór, gor, wstecz.""")
]


def fill() -> None:
    register(_T)
