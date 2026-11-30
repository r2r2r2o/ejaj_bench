# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=windbg-h-watki-zakleszczenie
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
"""windbg-h-watki-zakleszczenie — WinDbg: aplikacja stoi, a procesor jest bezczynny

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="windbg-h-watki-zakleszczenie", domain="windbg", level=4,
             tags=["edge", "statyczna"],
             title="WinDbg: aplikacja stoi, a procesor jest bezczynny",
             prompt=(
                 "Program przestaje odpowiadać, ale procesor nie jest zajęty. Zrzut nie pokazuje "
                 "gorącej pętli. Wyjaśnij, jakiego rodzaju problem podejrzewać i jak go potwierdzić "
                 "w debuggerze."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["zakleszczen", "zakleszcz", "blokad", "zamek", "mutex", "semafor", "czeka"],
                 ["wątk", "watek", "stos", "ramk", "callstack", "stosy"],
                 ["czekan", "oczekiwan", "wait", "sleep", "bezczynn", "zawieszon"],
                 ["wszystkie", "każd", "kazd", "porownan", "porownan", "zależnośc", "zaleznosc", "cykl"],
             ]),
             solution=(
                 "Bezczynny procesor przy zawieszeniu wskazuje na CZEKANIE, nie na liczenie: "
                 "najczęściej ZAKLESZCZENIE na BLOKADACH (ZAMEK, MUTEX, SEMAFOR) albo czekanie na "
                 "operację, która nigdy się nie zakończy (oczekiwanie na WAIT, uśpienie, "
                 "synchroniczne wezwanie do zablokowanego zasobu). Potwierdzenie: przejrzeć "
                 "STOSY WSZYSTKICH WĄTKÓW (nie tylko bieżącego), znaleźć te w stanie "
                 "OCZEKIWANIA i sprawdzić, na czym CZEKAJĄ. Kluczowe jest PORÓWNANIE "
                 "ZALEŻNOŚCI: wątek A trzyma zamek, którego chce B, a B trzyma ten, którego chce "
                 "A — CYKL w grafie oczekiwań. Wniosek: przy zawieszeniu patrzy się na wszystkie "
                 "wątki naraz i szuka cyklu, a nie na jeden najgorętszy."
             ),
             expect="Czekanie na blokadach, nie gorąca pętla; przejrzeć stosy wszystkich wątków i znaleźć cykl zależności.")
]


def fill() -> None:
    register(_T)
