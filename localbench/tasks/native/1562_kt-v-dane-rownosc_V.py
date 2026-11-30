# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kt-v-dane-rownosc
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
"""kt-v-dane-rownosc — Kotlin: dwa identyczne obiekty nie są równe w zbiorze

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kt-v-dane-rownosc", domain="kotlin", level=5,
             title="Kotlin: dwa identyczne obiekty nie są równe w zbiorze",
             prompt=(
                 "Dwa obiekty z tymi samymi wartościami pól nie są traktowane jako ten sam "
                 "element zbioru, choć wyglądają tak samo. Wyjaśnij, co decyduje o porównaniu w "
                 "tym języku, i jakie konsekwencje ma wybór jednej z dwóch konstrukcji."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["tożsamośc", "tozsamosc", "referencj", "ten sam obiekt", "adres", "identyczn"],
                 ["equals", "hashcode", "równoś", "rownos", "skrót", "skrot", "wartości pol", "wartosci pol"],
                 ["dziedzicz", "otwart", "finaln", "nie można dziedzicz", "nie mozna dziedzicz", "open"],
                 ["kopiowan", "copy", "niemutowaln", "val", "destrukturyzacj", "rozłączn", "rozlaczn"],
             ]),
             solution=(
                 "Równość ma dwa poziomy: TOŻSAMOŚĆ (ten sam obiekt w pamięci, operator "
                 "porównania referencji) i równość WARTOŚCI. Zwykła klasa korzysta z "
                 "tożsamości, więc dwa obiekty o tych samych POLACH nie są równe. Konstrukcja "
                 "typu danych generuje EQUALS i HASHCODE z pól zadeklarowanych w głównym "
                 "konstruktorze — dlatego działa porównywanie i klucze w zbiorach. "
                 "Konsekwencje: typ danych jest domyślnie FINALNY (nie da się dziedziczyć), "
                 "dostaje KOPIOWANIE z podmianą pól i DESTRUKTURYZACJĘ; pola spoza głównego "
                 "konstruktora NIE wchodzą do równości ani do skrótu — to najczęstsze źródło "
                 "błędu. Do kluczy w kolekcjach używać niezmiennych pól w konstruktorze."
             ),
             expect="""Tożsamość vs równość wartości; typ danych generuje equals/hashCode, jest finalny i kopiowalny.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kopiowan, copy, niemutowaln, val, destrukturyzacj, rozłączn, rozlaczn.""")
]


def fill() -> None:
    register(_T)
