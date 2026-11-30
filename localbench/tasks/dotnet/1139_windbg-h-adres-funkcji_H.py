# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=windbg-h-adres-funkcji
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
"""windbg-h-adres-funkcji — WinDbg: w stosie są adresy bez nazw

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="windbg-h-adres-funkcji", domain="windbg", level=4,
             tags=["edge", "statyczna"],
             title="WinDbg: w stosie są adresy bez nazw",
             prompt=(
                 "Na liście ramek widać wpisy z samymi liczbami, bez nazw, choć sąsiednie są "
                 "opisane. Wyjaśnij, co to oznacza i jak ustalić, skąd pochodzi taki wpis — czego "
                 "trzeba, żeby nazwy były dostępne, i co jeszcze może sprawić, że lista wygląda "
                 "niespójnie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["pust", "nieznan", "???", "niezidentyfikowan", "anonimow"],
                 ["bibliotek", "dll", "zakres", "obraz"],
                 ["symbol", "pdb", "ścieżk", "sciez", "wersj", "kompilacj"],
                 ["ramk", "stos", "wywołan", "wywolan", "uszkodzon", "nadpis", "odczyt"],
             ]),
             solution=(
                 "Adres BEZ NAZWY, czyli wpis PUSTY, oznacza, że debugger NIE ZNA SYMBOLU dla tego "
                 "ZAKRESU ADRESÓW "
                 "albo adres nie należy do żadnego znanego MODUŁU (biblioteki/DLL). Przyczyny: "
                 "brakujący SYMBOL, inna WERSJA/KOMPILACJA niż plik PDB, inna ŚCIEŻKA do serwera "
                 "symboli, kod generowany dynamicznie albo USZKODZONA RAMKA stosu (NADPISANY "
                 "stos). Ustalenie przynależności: sprawdzić, w jakim MODUŁU mieści się ADRES (lista "
                 "OBRAZÓW), porównać z zakresem i zweryfikować, czy WYWOŁANIE w tej RAMCE ma sens "
                 "względem sąsiednich. Praktyka: najpierw naprawić symbole, potem sądzić stos; "
                 "pojedyncza „dziwna” ramka w środku zwykle oznacza nadpisany stos, a nie "
                 "tajemniczą funkcję."
             ),
             expect="""Brak symbolu dla adresu albo obcy moduł; sprawdzić moduły, zgodność PDB i ewentualnie nadpisany stos.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: pust, nieznan, ???, niezidentyfikowan, anonimow, bibliotek, dll, zakres, obraz.""")
]


def fill() -> None:
    register(_T)
