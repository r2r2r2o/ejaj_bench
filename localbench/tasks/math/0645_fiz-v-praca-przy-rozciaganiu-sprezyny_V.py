# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fiz-v-praca-przy-rozciaganiu-sprezyny
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""fiz-v-praca-przy-rozciaganiu-sprezyny — Fizyka: praca przy rozciąganiu sprężyny to nie F·s (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fiz-v-praca-przy-rozciaganiu-sprezyny", domain="fizyka",
             level=5,
             title="Fizyka: praca przy rozciąganiu sprężyny to nie F·s (V)",
             prompt=(
                 "Żeby rozciągnąć sprężynę o 10 cm, trzeba użyć siły 20 N, a siła rośnie "
                 "proporcjonalnie do wydłużenia. Student liczy pracę jako 20 N · 0,1 m = 2 J. "
                 "Poprawny wynik jest dwa razy mniejszy. Wyjaśnij dlaczego i podaj wartość."
             ),
             max_tokens=850,
             evaluator=must_have([
                 ["1 j", "1 j", "1 dżul", "1 dzul", "0,5 · 20", "20 · 0,1 / 2", "połow", "polow"],
                 ["średni", "sredni", "przeciętn"],
                 ["całk", "pole pod", "polem", "pole trójkąta", "pole trojkata"],
                 ["kx", "k·x", "0,5 * k", "sprężyst", "sprezyst", "potencjaln"],
                 ["liniow", "proporcjonaln", "rośnie", "rosnie", "od zera"],
             ]),
             solution=(
                 "Praca nie wynosi F · s, bo siła NIE JEST STAŁA: rośnie od zera do 20 N. "
                 "Wzór W = F · s obowiązuje tylko dla siły o stałej wartości; tutaj trzeba "
                 "CAŁKOWAĆ (albo policzyć POLE POD wykresem siła–droga, czyli POLE TRÓJKĄTA "
                 "o podstawie 0,1 m i wysokości 20 N). Wynik to W = ½ · F · s = ½ · 20 · 0,1 = "
                 "1 J, a nie 2 J. Inaczej: praca równa się sile ŚREDNIEJ (10 N, bo siła rośnie "
                 "LINIOWO od ZERA do 20) pomnożonej przez drogę. Dla sprężyny o współczynniku k "
                 "siła wynosi k·x, więc energia POTENCJALNA SPRĘŻYSTOŚCI to Ep = ½ · k · x² — "
                 "i stąd bierze się ten współczynnik ½, którego student pominął. Błąd jest "
                 "typowy: wstawia się maksymalną siłę tak, jakby działała na całej drodze. Ta "
                 "sama pułapka czeka przy pompie, dźwigu i rozciąganiu liny — wszędzie, gdzie "
                 "opór rośnie wraz z przemieszczeniem. Warto zapamiętać proporcję: przy "
                 "liniowym wzroście siły od zera praca jest ZAWSZE POŁOWĄ iloczynu siły "
                 "końcowej i drogi."
             ),
             expect="W = ½·F·s = 1 J, bo siła rośnie liniowo od zera — całka/pole trójkąta.")
]


def fill() -> None:
    register(_T)
