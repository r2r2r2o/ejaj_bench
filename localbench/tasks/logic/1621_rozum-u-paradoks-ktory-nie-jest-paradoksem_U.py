# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-u-paradoks-ktory-nie-jest-paradoksem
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""rozum-u-paradoks-ktory-nie-jest-paradoksem — Rozumowanie: założenie, którego nikt nie sprawdził (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rozum-u-paradoks-ktory-nie-jest-paradoksem", domain="rozumowanie", level=6,
             tags=["edge"],
             title="Rozumowanie: założenie, którego nikt nie sprawdził (U)",
             prompt=(
                 "Zespół dowodzi, że nowy system będzie szybszy, wychodząc z założenia, że "
                 "„użytkownicy średnio czekają 4 s”. Ktoś zauważa, że 4 s to średnia z pomiarów "
                 "wykonanych tylko w godzinach 9–15. Wskaż, gdzie w tym rozumowaniu leży błąd, "
                 "jaki typ błędu to jest i jak go naprawić — nie tylko w tym jednym wniosku."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["założen", "zalozen", "przesłank", "przesłan", "przeslan", "ukryt"],
                 ["prób", "prob", "próby", "proby", "dobór", "dobor", "selekcj", "reprezentatywn"],
                 ["uogólnien", "uogolnien", "generalizacj", "ekstrapolacj", "poza zakres", "poza przedział"],
                 ["obciążen", "obciazen", "błąd systematyczn", "blad systematyczn", "stronnicz"],
                 ["weryfik", "sprawdź założenia", "sprawdz zalozenia", "obal", "fałsyfikac", "falsyfikac"],
             ]),
             solution=(
                 "Błąd nie jest w rachunku, tylko w ZAŁOŻENIU, które przyjęto bez sprawdzenia: "
                 "średnia z PRÓBY wziętej tylko z godzin 9–15 nie opisuje całego dnia. To błąd "
                 "DOBORU PRÓBY (obciążenie próby), a wniosek cierpi na UOGÓLNIENIE poza ZAKRES "
                 "danych — ekstrapolację z wąskiego okna na całość. Ma też cechy BŁĘDU "
                 "SYSTEMATYCZNEGO, jeśli okno pomiaru różni się od całej populacji; sam jego wybór "
                 "nie dowodzi jednak, czy i w którą stronę średnia całodzienna się różni. "
                 "Skutek dla decyzji: porównanie „nowy system 3 s vs stary 4 s” może odwrócić się "
                 "w godzinach szczytu. Naprawa nie polega na poprawieniu tej jednej liczby, ale "
                 "na procedurze WERYFIKACJI ZAŁOŻEŃ: przy każdym wniosku wypisać przesłanki, "
                 "sprawdzić, z jakiej POPULACJI pochodzą dane, zebrać pomiary z różnych godzin i "
                 "ważyć je według rzeczywistego ruchu oraz szukać danych, które mogłyby "
                 "wniosek OBALIĆ (fałsyfikacja) — zamiast zbierać potwierdzenia. Reguła: wniosek "
                 "jest tak mocny jak najsłabsze założenie, na którym stoi."
             ),
             expect="Błąd w niezweryfikowanym założeniu; niereprezentatywna próba i uogólnienie poza "
                    "zakres; obciążenie systematyczne; naprawa przez weryfikację/fałsyfikację założeń.")
]


def fill() -> None:
    register(_T)
