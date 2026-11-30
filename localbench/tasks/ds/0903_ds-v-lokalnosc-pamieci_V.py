# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-v-lokalnosc-pamieci
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""ds-v-lokalnosc-pamieci — Struktury: lista wskaźnikowa przegrywa z prostą tablicą

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ds-v-lokalnosc-pamieci", domain="struktury_danych", level=5,
             tags=["statyczna"],
             title="Struktury: lista wskaźnikowa przegrywa z prostą tablicą",
             prompt=(
                 "Dwie implementacje robią to samo, a jedna jest kilka razy szybsza przy tych "
                 "samych operacjach i tym samym rozmiarze danych. Wyjaśnij, co decyduje o różnicy, "
                 "i kiedy wybór mniej oczywisty staje się lepszy."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pamięc podręczn", "pamiec podreczn", "cache", "lokalnośc", "lokalnosc", "ciągłośc", "ciaglosc"],
                 ["tablic", "ciągł", "ciagl", "obok siebie", "zwart"],
                 ["wskaźnik", "wskaznik", "wskazują", "wskazuja", "skok", "rozproszon", "rozproszon"],
                 ["przejści", "przejsc", "iteracj", "sekwencyjn", "dodawan", "na koniec", "wstawian", "usuwanie"],
             ]),
             solution=(
                 "Różnicę robi PAMIĘĆ PODRĘCZNA: TABLICA trzyma elementy CIĄGŁE (obok siebie), "
                 "więc PRZEJŚCIE czyta je SEKWENCYJNIE i procesor wczytuje duże bloki z góry — "
                 "działa LOKALNOŚĆ. Lista WSKAŹNIKOWA rozrzuca elementy po stercie: każde "
                 "przejście to SKOK w nieznane miejsce i oczekiwanie na pamięć, co przy dużych "
                 "zbiorach dominuje nad czasem samego porównania. Wybór mniej oczywisty staje "
                 "się lepszy, gdy operacje to WSTAWIANIE i USUWANIE w środku albo na początku "
                 "oraz łączenie fragmentów — wtedy lista unika DODAWANIA na koniec i przenoszenia "
                 "całych bloków. Wniosek: asymptotyczne koszty bywają równe, a o wyniku decyduje "
                 "wzorzec dostępu do pamięci."
             ),
             expect="""Lokalność pamięci podręcznej: ciągła tablica czytana sekwencyjnie; lista wygrywa przy wstawianiu w środku.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wskaźnik, wskaznik, wskazują, wskazuja, skok, rozproszon, rozproszon.""")
]


def fill() -> None:
    register(_T)
