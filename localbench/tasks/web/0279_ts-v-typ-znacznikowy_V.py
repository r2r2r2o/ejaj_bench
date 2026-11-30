# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ts-v-typ-znacznikowy
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""ts-v-typ-znacznikowy — TypeScript: rozróżnienie dwóch identyfikatorów

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="ts-v-typ-znacznikowy", domain="typescript", level=5,
             title="TypeScript: rozróżnienie dwóch identyfikatorów",
             prompt=(
                 "Chcesz, by dwa identyfikatory będące napisami — jeden użytkownika, drugi "
                 "zamówienia — nie były wzajemnie przypisywalne. Opisz technikę i jej koszt."
             ),
             max_tokens=650,
             # F0475: przecięcie string & {brand} JEST podtypem string (spełnia
             # każdy człon) — odwrócenie tego kierunku to błąd. Strażnik zbija
             # tezę „brand nie przypisuje się do string".
             evaluator=reject_specific_claim(must_have([
                 ["brand", "branded", "opaque", "nominaln"],
                 ["&", "przecięc", "intersection"],
                 ["rzutowan", "rzut", "as UserId", "as OrderId"],
                 ["erased", "znik", "nie istnieje w runtime", "kasowan"],
                 ["walidacj", "sprawdza", "runtime"],
                 ["do string", "do napisu", "do gołego", "podtyp", "podzbior"],
             # Wzorce strażnika BEZ diakrytyków: body jest foldowane, wzorce nie.
             ]), ["nie jest przypisywaln\\w* do (golego |zwyklego |string|napisu)",
                   "nie przypisze\\w* do string", "ani do golego napisu",
                   "nie da sie przypisac do string", "nie mozna przypisac do string"]),
             solution=(
                 "Technika to typy ZNACZNIKOWE (branded, inaczej opaque): `type UserId = string & "
                 "{ readonly __brand: 'UserId' }`. Przecięcie (`&`) z fantomowym polem sprawia, że "
                 "`UserId` nie jest przypisywalny do `OrderId` — TS zachowuje się wtedy "
                 "NOMINALNIE między brandami. Ale uwaga na kierunek: brand JEST PODTYPEM gołego "
                 "napisu, więc `UserId` przypisze się DO STRING bez rzutowania (przecięcie "
                 "spełnia każdy człon); to goły napis nie spełnia brandu i wymaga RZUTOWANIA "
                 "(`as UserId`) w jednym, kontrolowanym miejscu. Koszt: znacznik istnieje tylko "
                 "w typach, jest ERASED w kompilacji i NIE ISTNIEJE W RUNTIME, więc poprawność "
                 "danych i tak musi sprawdzić WALIDACJA przy wejściu."
             ),
             expect="""Branded types przez & z fantomowym polem; erased, wymaga rzutowania i walidacji.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: do string, do napisu, do gołego, podtyp, podzbior.""")
]


def fill() -> None:
    register(_T)
