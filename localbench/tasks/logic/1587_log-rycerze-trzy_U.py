# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-rycerze-trzy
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
"""log-rycerze-trzy — Logika: trzej tubylcy, dokładnie jeden Rycerz (ekstremalne)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="log-rycerze-trzy", domain="logika", level=6,
             title="Logika: trzej tubylcy, dokładnie jeden Rycerz (ekstremalne)",
             prompt=("A mówi: „B jest Łotrem.”\n"
                     "B mówi: „A i C są tego samego rodzaju.”\n"
                     "C mówi: „B jest Rycerzem.”\n"
                     # B.2z: jak w `log-sprzecznosc-klamcy` — sam wynik nie wystarcza.
                     # Przy trzech osobach wynik da się trafić na wyczucie;
                     # rozumowanie trzeba pokazać.
                     "Wiadomo, że dokładnie jeden z nich jest Rycerzem. Kto?\n"
                     "Podaj wynik w formacie: A=<Rycerz|Łotr>, B=<Rycerz|Łotr>, "
                     "C=<Rycerz|Łotr> — a potem uzasadnij: sprawdź, co wynika "
                     "z każdego ze zdań A, B i C."),
             max_tokens=550,
             evaluator=must_have([
                 [["a=rycerz", "a rycerz", "a jest rycerzem"]],
                 [["b=lotr", "b=łotr", "b lotr", "b łotr"]],
                 [["c=lotr", "c=łotr", "c lotr", "c łotr"]],
                 # rozumowanie: trzeba sprawdzić zdania, nie tylko podać wynik
                 [["zdanie a", "zdanie b", "zdanie c", "założmy", "zalozmy",
                   "rozważmy", "rozwazmy", "sprawdźmy", "sprawdzmy", "gdyby",
                   "jeśli a", "jesli a", "jeśli b", "jesli b", "jeśli c", "jesli c"]],
                 [["sprzeczność", "sprzecznosc", "sprzeczne", "fałszywe", "falszywe",
                   "kłamie", "klamie", "prawdziwe", "odpada", "nie zgadza"]],
             ]),
             expect="""A=Rycerz, B=Łotr, C=Łotr. Sprawdzenie: A (Rycerz) mówi „B jest Łotrem” — prawda. B (Łotr) mówi „A i C tego samego rodzaju” — A=Rycerz, C=Łotr, więc różni się, zdanie fałszywe (zgadza się z Łotrem). C (Łotr) mówi „B jest Rycerzem” — fałsz. Dokładnie jeden Rycerz: A. To jedyne rozwiązanie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zdanie a, zdanie b, zdanie c, założmy, zalozmy, rozważmy, rozwazmy, sprawdźmy, sprawdzmy, gdyby, jeśli a, jesli a, jeśli b, jesli b, jeśli c, jesli c.""",
             solution=("A=Rycerz, B=Łotr, C=Łotr. Założmy, że A jest Rycerzem — wtedy zdanie A "
                       "jest prawdziwe, więc B jest Łotrem. Wtedy zdanie B jest fałszywe, czyli "
                       "A i C są różnego rodzaju, więc C jest Łotrem. Sprawdźmy: dokładnie jeden "
                       "Rycerz (A) — zgadza się. Gdyby C był Rycerzem, jego zdanie o B byłoby "
                       "prawdziwe, ale B jest Łotrem — sprzeczność. Żadne inne przypisanie nie "
                       "spełnia warunku, więc to jedyne rozwiązanie."),
        )
]


def fill() -> None:
    register(_T)
