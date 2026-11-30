# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-v-wniosek-ktory-nie-wynika
# verifier_kind=consistency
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
"""rozum-v-wniosek-ktory-nie-wynika — Rozumowanie: wniosek, który pasuje do świata (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rozum-v-wniosek-ktory-nie-wynika", domain="rozumowanie", level=5,
             tags=["edge"],
             title="Rozumowanie: wniosek, który pasuje do świata (V)",
             prompt=(
                 "„Wszyscy, którzy zdali egzamin, uczyli się z notatek. Ala zdała egzamin, więc "
                 "uczyła się z notatek.” Zdanie brzmi poprawnie, a jest w nim ukryty błąd — "
                 "albo go nie ma. Rozstrzygnij i uzasadnij, a potem oceń odwrotność: „Kto uczył "
                 "się z notatek, ten zdał”."
             ),
             max_tokens=900,
             evaluator=must_have([
                 # treść zadania zawiera „wynika", „błąd" i „warunek" — punkt musi wymagać
                 # NAZWY reguły i odwrócenia implikacji, nie powtórzenia słów z promptu
                 ["modus ponens", "poprzednik", "podstawia poprzednik", "zachodzi implikacj"],
                 ["afirmacja następnika", "afirmacj nastepnika", "afirmacja nastepnika",
                  "odwrócenie implikacji", "odwrocenie implikacji", "konwers"],
                 ["warunkiem koniecznym", "warunek konieczn", "nie wystarczaj", "nie jest wystarczaj"],
                 ["jeśli b, to a", "jezeli b, to a", "b → a", "b -> a", "nie wynika „jeśli b"],
                 ["jeśli nie b", "jezeli nie b", "nie b, to nie a", "kontrapozycj"],
             ]),
             solution=(
                 "Pierwsze rozumowanie jest POPRAWNE i nie ma w nim błędu: to MODUS PONENS. "
                 "Przesłanka „wszyscy, którzy zdali, uczyli się z notatek” ma postać „jeśli zdał, "
                 "to się uczył”, a „Ala zdała” podstawia POPRZEDNIK, więc wniosek wynika "
                 "nieuchronnie. Inaczej jest z ODWROTNOŚCIĄ: „kto uczył się z notatek, ten zdał” "
                 "NIE WYNIKA — to błąd AFIRMACJI NASTĘPNIKA (odwrócenie implikacji). Zdanie "
                 "wyjściowe mówi, że notatki są WARUNKIEM KONIECZNYM (bez nich nie ma zdania), "
                 "a nie WYSTARCZAJĄCYM (z nich samo zdanie nie wynika). Ktoś, kto się uczył z "
                 "notatek, mógł nie zdać z innego powodu. Kluczowa różnica: z „jeśli A to B” "
                 "wynika „jeśli nie B, to nie A”, ale NIE wynika „jeśli B, to A”."
             ),
             expect="""Pierwsze zdanie poprawne (modus ponens); odwrotność to błąd afirmacji następnika; notatki są warunkiem koniecznym, nie wystarczającym.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: afirmacja następnika, afirmacj nastepnika, afirmacja nastepnika, odwrócenie implikacji, odwrocenie implikacji, konwers, jeśli b, to a, jezeli b, to a, b → a, b -> a, nie wynika „jeśli b, jeśli nie b, jezeli nie b, nie b, to nie a, kontrapozycj.""")
]


def fill() -> None:
    register(_T)
