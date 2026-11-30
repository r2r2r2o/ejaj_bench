# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-v-hash-do-hasel
# verifier_kind=rubric_judge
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
"""crypto-v-hash-do-hasel — Kryptografia: szybka funkcja skrótu zamiast funkcji dla haseł

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="crypto-v-hash-do-hasel", domain="kryptografia", level=5,
             tags=["statyczna"],
             title="Kryptografia: szybka funkcja skrótu zamiast funkcji dla haseł",
             prompt=(
                 "System przechowuje skróty haseł policzone funkcją projektowaną do "
                 "weryfikacji integralności plików. Wyjaśnij, dlaczego to zły wybór, i czym "
                 "różnią się oba zastosowania."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["szybk", "przepustowoś", "przepustowosc", "milion", "kart", "obliczen na sekund", "gpu"],
                 ["zgadywan", "słownik", "slownik", "odgadn", "prób", "prob", "atak", "łam"],
                 ["iteracj", "powtórz", "powtorz", "wolniejsz", "spowoln", "koszt", "pamięci", "pamieci"],
                 ["integralnośc", "integralnos", "pliku", "porównan", "porownan", "wykrycie zmian", "przypadkow"],
             ]),
             solution=(
                 "Funkcja do integralności ma być SZYBKA: liczy się PREFIKSEM PRZEPUSTOWOŚCI, a "
                 "szybkość nie jest wadą. Przy hasłach szybkość jest wadą, bo napastnik ZGADUJE "
                 "kandydatów — przy milionie prób na sekundę (a na kartach graficznych znacznie "
                 "więcej) SŁOWNIK i warianty łamane są w godziny. Dlatego hasła przetwarza się "
                 "funkcją celowo WOLNĄ i KOSZTOWNĄ: wiele ITERACJI, duża PAMIĘĆ, regulowany "
                 "KOSZT, żeby jedno sprawdzenie trwało zauważalny ułamek sekundy i mnożyło pracę "
                 "napastnika. Integralność natomiast potrzebuje szybkiego liczenia wielu plików i "
                 "odporności na KOLIZJE — to inny cel, inne parametry."
             ),
             expect="""Funkcja integralności ma być szybka; przy hasłach szybkość pomaga napastnikowi, więc potrzebne iteracje.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zgadywan, słownik, slownik, odgadn, prób, prob, atak, łam.""")
]


def fill() -> None:
    register(_T)
