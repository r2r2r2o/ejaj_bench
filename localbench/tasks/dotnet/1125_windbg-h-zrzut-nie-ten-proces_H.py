# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=windbg-h-zrzut-nie-ten-proces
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
"""windbg-h-zrzut-nie-ten-proces — WinDbg: zrzut otwiera się, ale stos nie ma sensu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="windbg-h-zrzut-nie-ten-proces", domain="windbg", level=4,
             tags=["edge", "statyczna"],
             title="WinDbg: zrzut otwiera się, ale stos nie ma sensu",
             prompt=(
                 "Otwarto plik zrzutu z serwera firmowego. Stos wygląda na przypadkowe adresy, "
                 "nazwy funkcji się nie zgadzają, a analiza wskazuje miejsce, którego nikt nie "
                 "kojarzy. Wyjaśnij, co trzeba ustalić najpierw — od czego zależy wiarygodność "
                 "takiej analizy — i jak zorganizować pracę, by pomyłka się nie powtórzyła."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wersj", "kompilacj", "build", "numer", "zgodn", "pasuje", "ten sam", "wydani"],
                 ["symbol", "pdb", "ścieżk", "sciez", "cache"],
                 ["architektur", "bit", "x86", "x64", "proces", "zrzut", "dump"],
                 ["artefakt", "archiw", "przechowywan", "katalogowan"],
             ]),
             solution=(
                 "Najpierw sprawdzić, czy zrzut pochodzi z TEJ SAMEJ KOMPILACJI i tej samej "
                 "ARCHITEKTURY co pliki, którymi się go otwiera: inne NUMERY WERSJI/BUILD, inna "
                 "liczba BITÓW albo inny PROCES dają bezsensowny stos, bo adresy i przesunięcia "
                 "nie pasują. Potem SYMBOLE: właściwa ŚCIEŻKA do serwera symboli, właściwy CACHE i "
                 "pliki PDB dla tej kompilacji — bez nich nazwy funkcji są zgadywane, a ramki "
                 "przesunięte. Poprawka systemowa: archiwizować ARTEFAKTY (binaria + symbole + "
                 "numer kompilacji) dla każdego wydania i oznaczać ZRZUT numerem BUILD, żeby "
                 "dopasowanie było natychmiastowe. Wniosek: analiza zrzutu zaczyna się od "
                 "ustalenia tożsamości, nie od komend."
             ),
             expect="Ta sama kompilacja i architektura, właściwe PDB i ścieżka symboli; archiwizować artefakty i oznaczać zrzuty numerem build.")
]


def fill() -> None:
    register(_T)
