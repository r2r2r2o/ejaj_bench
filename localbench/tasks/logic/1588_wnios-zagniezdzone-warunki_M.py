# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wnios-zagniezdzone-warunki
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""wnios-zagniezdzone-warunki — Wnioskowanie: cztery warunki, jedna odpowiedź

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wnios-zagniezdzone-warunki", domain="wnioskowanie", level=3,
             title="Wnioskowanie: cztery warunki, jedna odpowiedź",
             prompt=("Wiadomo, że:\n"
                     "1) Jeśli projekt zostanie zatwierdzony, budżet wzrośnie.\n"
                     "2) Jeśli budżet wzrośnie, zespół dostanie premię.\n"
                     "3) Jeśli zespół dostanie premię, to dział HR musi zaakceptować wniosek.\n"
                     "4) HR **nie** zaakceptował wniosku.\n"
                     "Jaki wniosek o projekcie wynika z tych przesłanek? Podaj go jednym zdaniem "
                     "i nazwij schemat wnioskowania, którego użyłeś, wskazując, od której "
                     "przesłanki zaczynasz."),
             max_tokens=350,
             evaluator=must_have([
                 [["nie zostal zatwierdzon", "nie został zatwierdzon", "nie bedzie zatwierdzon",
                   "nie będzie zatwierdzon", "nie zatwierdzon", "nie przyjety", "nie przyjęty"]],
                 [["modus tollens", "przez zaprzeczenie", "kontrapozycj", "od konca",
                   "od końca", "w tyl", "wstecz", "lancuch", "łańcuch"]],
                 # „nie zatwierdzony" i „łańcuch" ma w treści — punkt musi wymagać
                 # ŚCIEŻKI (brak premii, brak budżetu), nie samego powtórzenia wniosku
                 [["premii nie", "premia nie", "brak premii", "nie dostanie premii",
                   "budzet nie wzrosl", "budżet nie wzrósł", "brak budzetu", "brak budżetu",
                   "nie wzrosl", "nie wzrósł", "brak c", "brak b", "brak a",
                   "brak akceptacji", "brak d"]],
             ]),
             expect="Projekt NIE został zatwierdzony. Łańcuch implikacji: zatwierdzenie → budżet → "
                    "premia → akceptacja HR. Skoro HR nie zaakceptował, to przez modus tollens "
                    "premii nie było, budżet nie wzrósł, a projekt nie został zatwierdzony. "
                    "Uwaga: z braku zatwierdzenia nie wynika nic o tym, czy projekt jest zły.",
             solution="Projekt nie został zatwierdzony. Łańcuch A→B→C→D plus brak D daje przez "
                      "modus tollens brak C, potem brak B i brak A. To jedyny wniosek uprawniony "
                      "— o jakości projektu nie wiemy nic.")
]


def fill() -> None:
    register(_T)
