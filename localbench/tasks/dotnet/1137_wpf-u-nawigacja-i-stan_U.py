# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wpf-u-nawigacja-i-stan
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""wpf-u-nawigacja-i-stan — WPF: stan ekranów gubi się przy przełączaniu widoków

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wpf-u-nawigacja-i-stan", domain="wpf", level=6,
             tags=["statyczna"],
             title="WPF: stan ekranów gubi się przy przełączaniu widoków",
             prompt=(
                 "Aplikacja przełącza ekrany, ale po powrocie filtry i rozwinięcia są "
                 "wyzerowane, a dane pobierane od nowa. Opisz, jak zorganizować to, co ma "
                 "przetrwać przełączenie, i jak zarządzać życiem poszczególnych ekranów."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["stan", "zapamiętan", "zapamietan", "przechowywan", "utrzyman"],
                 ["model", "viewmodel", "danych", "warstw", "oddziel", "wlasciwosc"],
                 ["cykl", "życia", "zycia", "utworzen", "odtworzen", "cache", "bufor", "trzyman"],
                 ["ład", "lad", "odśwież", "odswiez", "ponown", "raz", "leniw"],
                 ["nawigacj", "przełączan", "przelaczan", "widok", "ekran", "zakres"],
             ]),
             solution=(
                 "Stan powinien mieszkać w MODELU WIDOKU (albo szerzej: w WARSTWIE stanu), a nie "
                 "w kontrolkach: WTEDY przełączanie WIDOKÓW go nie gubi, bo nowy widok wiąże się "
                 "z tym samym modelem. Drugi element to CYKL ŻYCIA: decyzja, czy widok/model jest "
                 "TWORZONY za każdym razem, czy TRZYMANY w BUFORZE/CACHE przez czas życia "
                 "NAWIGACJI. Trzeci: ŁADOWANIE DANYCH — raz na wejście albo LENIWE, z jawnym "
                 "odświeżeniem, zamiast przy każdym powrocie. Czwarty: ZAKRES stanu — co jest "
                 "wspólne dla aplikacji, co dla ekranu, a co dla okna dialogowego. Wniosek: "
                 "problemy z „gubieniem się” stanu biorą się z trzymania go w miejscu o krótkim "
                 "ŻYCIU i z braku jawnej decyzji o ODTWORZENIU."
             ),
             expect="Stan w modelu widoku, jawny cykl życia i bufor widoków, ładowanie raz/leniwie, wyraźny zakres stanu.")
]


def fill() -> None:
    register(_T)
