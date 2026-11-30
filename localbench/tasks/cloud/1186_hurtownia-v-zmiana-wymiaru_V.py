# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=hurtownia-v-zmiana-wymiaru
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""hurtownia-v-zmiana-wymiaru — Hurtownia: fakt a zmiana wymiaru (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-v-zmiana-wymiaru", domain="hurtownia", level=5, tags=["statyczna"],
             title="Hurtownia: fakt a zmiana wymiaru (very hard)",
             prompt=(
                 "Fakt sprzedaży zapisano 1 marca, wskazując wiersz wymiaru klienta "
                 "z adresem A. W kwietniu klient zmienił adres na B (SCD typ 2).\n"
                 "Raport ma odtworzyć adres na dzień sprzedaży i łączy fakt z pierwotnie "
                 "wskazanym wierszem wymiaru. Jaki adres pokaże i dlaczego? Czy inny "
                 "raport grupujący tę sprzedaż według aktualnego adresu sam przez to "
                 "zmienia stare dane?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["adres a", "stary adres", "a —", "a,"],
                 ["klucz", "surrogate", "wskazuj", "wskaźnik", "foreign key"],
                 ["snapshot", "stan na moment", "w momencie", "historyczn"],
                 ["restatement", "przelicz", "nadpis", "aktualizacj", "zmieni historię", "zmieni historie"],
                 ["bieżąc", "aktualny adres", "gdyby raport", "jeśli wymiar nadpisany"],
             ]),
             solution=(
                 'Przy opisanym połączeniu raport pokaże adres A: klucz faktu wskazuje '
                 'zachowany historyczny wiersz wymiaru, czyli stan na moment sprzedaży. '
                 'Adres B byłby niezgodny z wymaganiem tego konkretnego raportu. '
                 'Osobny raport as-is może jednak grupować dawną sprzedaż według bieżącego '
                 'adresu B bez nadpisywania historycznych wierszy — zależy to od kontraktu '
                 'i sposobu łączenia. Rzeczywiste nadpisanie atrybutu w starym wierszu '
                 '(jak w SCD1) zmieniłoby historyczny obraz.'
             ),
             expect="""Adres A z klucza technicznego faktu; błędem jest nadpisywanie (SCD1).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: snapshot, stan na moment, w momencie, historyczn, bieżąc, aktualny adres, gdyby raport, jeśli wymiar nadpisany.""")
]


def fill() -> None:
    register(_T)
