# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mvvm-v-walidacja-formularza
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
"""mvvm-v-walidacja-formularza — MVVM: walidacja blokuje zapis, ale użytkownik nie wie dlaczego

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-v-walidacja-formularza", domain="mvvm", level=5,
             tags=["statyczna"],
             title="MVVM: walidacja blokuje zapis, ale użytkownik nie wie dlaczego",
             prompt=(
                 "Ekran nie pozwala zapisać, a żadne pole nie jest wskazane jako wadliwe. "
                 "Wyjaśnij, jak zbudować sprawdzanie poprawności, żeby stan i komunikat były "
                 "spójne z tym, co widzi użytkownik."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["reguł", "regul", "walidator", "warunek poprawnoś", "warunek poprawnos", "ograniczen"],
                 ["błąd na polu", "blad na polu", "wskazanie pola", "opis błędu", "opis bledu", "informacj zwrotn"],
                 ["zbiorcz", "zbiorcz", "podsum", "agregacj", "wszystkie błędy", "wszystkie bledy", "lista"],
                 ["to samo źródło", "to samo zrodlo", "jedno źródło", "jedno zrodlo", "duplikacj", "rozjazd"],
             ]),
             solution=(
                 "Stan „nie można zapisać” musi wynikać z TYCH SAMYCH REGUŁ, które produkują "
                 "KOMUNIKATY — jedno źródło prawdy: Wskazanie Pola i OPIS BŁĘDU płyną z tej "
                 "samej reguły, co blokada. Gdy dostępność przycisku liczy się osobnym "
                 "warunkiem, a komunikaty z innego zestawu reguł, powstaje ROZJAZD: blokada bez "
                 "wskazania pola i użytkownik nie wie, co poprawić. Budowa: (1) reguły "
                 "przypisane do właściwości, z komunikatem i identyfikatorem pola; (2) stan "
                 "formularza jako AGREGACJA wyników tych reguł — zbiorcza lista BŁĘDÓW, z której "
                 "wynika zarówno blokada, jak i podsumowanie; (3) walidacja przy zmianie i przy "
                 "próbie zapisu, bez duplikowania warunków w różnych warstwach. Dodatkowo: "
                 "komunikat ma mówić, JAK poprawić, a nie tylko że jest źle, i nie może znikać "
                 "przy każdym odświeżeniu listy."
             ),
             expect="Jedno źródło reguł dla dostępności i komunikatów; agregacja błędów i wskazanie pola.")
]


def fill() -> None:
    register(_T)
