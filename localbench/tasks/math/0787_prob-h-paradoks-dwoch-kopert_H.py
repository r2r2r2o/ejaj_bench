# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-h-paradoks-dwoch-kopert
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
"""prob-h-paradoks-dwoch-kopert — Probabilistyka: dwie koperty i „zawsze się opłaca zamienić” (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prob-h-paradoks-dwoch-kopert", domain="probabilistyka",
             level=4, tags=["edge"],
             title="Probabilistyka: dwie koperty i „zawsze się opłaca zamienić” (H)",
             prompt=(
                 "W jednej kopercie jest X zł, w drugiej 2X. Wybierasz kopertę, zaglądasz do "
                 "środka: jest 100 zł. Rozumowanie: w drugiej jest albo 50, albo 200 zł, "
                 "średnio 125 — czyli więcej niż 100, więc warto się zamienić. Gdzie jest błąd?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["rozkład", "rozkładu", "rozkładu", "rozkład", "apriori", "prior", "założeni"],
                 ["nie wiadomo", "nie znamy", "nieznan", "nie jest znany", "nie istnieje"],
                 ["nieskończon", "nieskonczon", "niewłaściw", "niewlasciw", "nie ma takiego",
                  "nie może być jednostajn"],
                 ["50 i 200", "50 lub 200", "50 albo 200", "50, 200"],
                 ["1/2", "pół na pół", "pol na pol", "nie są równie prawdopodobne",
                  "nie sa rownie prawdopodobne", "równe prawdopodobieństw"],
             ]),
             solution=(
                 "Błąd polega na tym, że przypisuje się prawdopodobieństwo 1/2 (PÓŁ NA PÓŁ) "
                 "dwóm hipotezom — „50 albo 200” — bez żadnego ROZKŁADU apriori. Żeby policzyć "
                 "wartość oczekiwaną, trzeba wiedzieć, z jakiego rozkładu pochodzi X. Jeśli "
                 "przyjmiemy, że każda kwota jest równie prawdopodobna, to rozkład musi być "
                 "JEDNOSTAJNY na zbiorze NIESKOŃCZONYM — a taki rozkład NIE ISTNIEJE (nie da się "
                 "unormować prawdopodobieństw do 1). Zatem założenie „średnio 125” jest "
                 "nieuprawnione: 50 i 200 to nie są równie prawdopodobne przypadki, a ich "
                 "prawdopodobieństwa zależą od rozkładu, którego NIE ZNAMY. Gdy rozkład jest "
                 "znany i skończony, rachunek wychodzi inaczej i zamiana bywa opłacalna lub nie "
                 "— zależnie od tego, co wiemy o kwotach. Kluczowa obserwacja: to samo "
                 "rozumowanie działa dla KAŻDEJ zaobserwowanej kwoty („jest 7 zł → zamieniaj”, "
                 "„jest 7000 → zamieniaj”), więc prowadzi do wniosku, że zamiana zawsze się "
                 "opłaca — a skoro obie koperty są symetryczne, wniosek musi być fałszywy. "
                 "Symetria jest tu jedyną solidną informacją: bez wiedzy o rozkładzie żadna "
                 "strategia nie jest lepsza od rzutu monetą."
             ),
             expect="Błąd: prawdopodobieństwa 1/2 dla 50 i 200 wymagają rozkładu apriori, którego "
                    "nie ma (jednostajny na nieskończonym zbiorze nie istnieje).")
]


def fill() -> None:
    register(_T)
