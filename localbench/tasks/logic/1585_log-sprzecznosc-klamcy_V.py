# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-sprzecznosc-klamcy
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""log-sprzecznosc-klamcy — Logika: wyspa kłamców (bardzo trudne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="log-sprzecznosc-klamcy", domain="logika", level=5,
             title="Logika: wyspa kłamców (bardzo trudne)",
             prompt=("Na wyspie każde zdanie wypowiedziane przez tubylca jest prawdziwe tylko wtedy, "
                     "gdy mówi je Rycerz (zawsze prawda); Łotr zawsze kłamie. Spotykasz A i B.\n"
                     "A mówi: „Dokładnie jeden z nas to Łotr.”\n"
                     "B mówi: „A jest Łotrem.”\n"
                     # B.2z: PROMPT PRZEFORMULOWANY — dotąd prosił tylko o format,
                     # więc odpowiedź „A=Rycerz, B=Łotr" była ZGODNA z poleceniem,
                     # a mimo to nie da się jej odróżnić od trafienia przypadkiem.
                     # Teraz prompt wymaga i formatu, i sprawdzenia obu zdań.
                     "Kim są A i B?\n"
                     "Podaj wynik w formacie: A=<Rycerz|Łotr>, B=<Rycerz|Łotr> — "
                     "a potem uzasadnij w dwóch zdaniach: co wynika ze zdania A "
                     "i co ze zdania B."),
             max_tokens=500,
             evaluator=must_have([
                 [["a=rycerz", "a rycerz", "a jest rycerzem", "a: rycerz"]],
                 [["b=lotr", "b=łotr", "b lotr", "b łotr", "b jest lotrem", "b: łotr"]],
                 # B.2z: ZADANIE MA BYĆ ROZUMOWANIEM, NIE ZGADYWANIEM.
                 # Wcześniej wystarczyły dwie litery w formacie („A=Rycerz, B=Łotr" —
                 # 16 znaków) i to dawało PEŁNY PUNKT na poziomie 4. Odpowiedź
                 # wyglądała identycznie przy trafieniu i przy zbiegu okoliczności.
                 # Teraz trzeba pokazać, że sprawdzono zdanie A i zdanie B.
                 [["zdanie a", "zdanie a jest prawdziwe", "a mówi prawdę", "a mowi prawde",
                   "dokładnie jeden", "dokladnie jeden", "a jest rycerzem, więc",
                   "a jest rycerzem, wiec", "jeśli a jest rycerzem", "jesli a jest rycerzem",
                   "zakładając, że a", "zakladajac, ze a"]],
                 [["b kłamie", "b klamie", "b kłamie", "zdanie b", "b jest łotrem",
                   "b jest lotrem", "fałszywe", "falszywe", "sprzeczność", "sprzecznosc",
                   "b mówi nieprawdę", "b mowi nieprawde"]],
             ]),
             expect="A=Rycerz, B=Łotr. Jeśli A jest Rycerzem, jego zdanie jest prawdziwe: dokładnie "
                    "jeden Łotr — czyli B. B kłamie twierdząc, że A jest Łotrem. Sprawdzamy "
                    "alternatywę: A=Łotr → zdanie A fałszywe (Łotrów jest 0 lub 2). Jeśli A=Łotr, "
                    "to B mówi prawdę, więc B=Rycerz i mamy dokładnie jednego Łotra — ale wtedy "
                    "zdanie A byłoby prawdziwe, sprzeczność. Jedno rozwiązanie: A=Rycerz, B=Łotr.",
             solution="A=Rycerz, B=Łotr. A mówi prawdę: dokładnie jeden z nich jest Łotrem (B). "
                      "B kłamie, więc jego zdanie „A jest Łotrem” jest fałszywe — zgadza się. "
                      "Założenie A=Łotr prowadzi do sprzeczności, bo wtedy B mówiłby prawdę "
                      "i Łotrów byłoby dokładnie jednego, co czyniłoby zdanie A prawdziwym.")
]


def fill() -> None:
    register(_T)
