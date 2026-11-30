# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kt-v-przeciążenie-funkcji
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
"""kt-v-przeciążenie-funkcji — Kotlin: wywołanie trafia w nieoczekiwaną wersję funkcji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kt-v-przeciążenie-funkcji", domain="kotlin", level=5,
             title="Kotlin: wywołanie trafia w nieoczekiwaną wersję funkcji",
             prompt=(
                 "Masz dwie wersje funkcji przyjmującej różne typy, a wywołanie z wartością "
                 "liczbową trafia w wersję, której się nie spodziewano. Wyjaśnij regułę wyboru "
                 "i jak pisać kod odporny na takie niespodzianki."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["przeciążen", "przeciazen", "overload", "sygnatur", "liczba parametr"],
                 ["statyczn", "kompilacj", "typ zadeklarowan", "typ zmiennej", "nie wartość", "nie wartosc"],
                 ["najbardziej szczegółow", "najbardziej szczegolow", "najlepiej dopasowan", "bliższ", "blizs", "dokładniejsz", "dokladniejsz"],
                 ["jawn", "rzutowan", "nazwa parametru", "konwersj", "unikaj przeciążeń", "unikaj przeciazen", "jedna funkcj"],
             ]),
             solution=(
                 "Wybór przeciążenia jest STATYCZNY: decyduje TYP ZADEKLAROWANY zmiennej w "
                 "chwili KOMPILACJI, nie rzeczywista wartość. Gdy pasuje kilka wersji, "
                 "kompilator bierze NAJLEPIEJ DOPASOWANĄ (najbardziej szczegółową), a przy "
                 "typach liczbowych dochodzi jeszcze konwersja — i wynik bywa zaskakujący. "
                 "Dlatego kod odporny: używać JAWNYCH RZUTOWAŃ albo argumentów NAZWANYCH, "
                 "unikać przeciążeń różniących się tylko typem liczbowym, a zamiast tego "
                 "stosować JEDNĄ funkcję z parametrem albo typami domenowymi. Uwaga: przy "
                 "wywołaniu przez referencję do funkcji o typie ogólnym wybór też jest "
                 "statyczny, więc „sprytne” uogólnienie potrafi wybrać niewłaściwą gałąź."
             ),
             expect="""Wybór statyczny po zadeklarowanym typie; najbardziej szczegółowa wersja. Jawne rzutowania, jedna funkcja.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: przeciążen, przeciazen, overload, sygnatur, liczba parametr.""")
]


def fill() -> None:
    register(_T)
