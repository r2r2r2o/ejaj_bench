# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cpp-v-kolejnosc-inicjalizacji-pol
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
"""cpp-v-kolejnosc-inicjalizacji-pol — C++: lista inicjalizacyjna w złej kolejności (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cpp-v-kolejnosc-inicjalizacji-pol", domain="cpp",
             level=5,
             title="C++: lista inicjalizacyjna w złej kolejności (V)",
             prompt=(
                 "Konstruktor wygląda tak:\n\n"
                 "```cpp\n"
                 "class Bufor {\n"
                 "    int pojemnosc_;\n"
                 "    std::vector<int> dane_;\n"
                 "public:\n"
                 "    Bufor(int n) : pojemnosc_(n), dane_(pojemnosc_) {}\n"
                 "};\n"
                 "```\n\n"
                 "Kompilator ostrzega o kolejności, ale kod się kompiluje i wektor ma losowy "
                 "rozmiar. Wyjaśnij mechanizm."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["kolejność", "kolejnosc", "kolejności", "kolejnosci"],
                 ["deklaracj", "deklaracji", "zadeklarowan", "w klasie", "w definicji"],
                 ["lista inicjalizacyjna", "listy inicjalizacyjnej", "inicjalizacyjn", "ini"],
                 ["niezainicjalizowan", "niezainicjalizowan", "śmieci", "smieci", "nieokreślon",
                  "nieokreslon", "przed"],
                 ["-wreorder", "wreorder", "reorder", "ostrzeżen", "ostrzezen"],
             ]),
             solution=(
                 "Pola są inicjalizowane w KOLEJNOŚCI DEKLARACJI w klasie, a nie w kolejności "
                 "zapisu na LIŚCIE INICJALIZACYJNEJ (inicjalizacyjn ini inicjalizacja zawsze po "
                 "deklaracji). Najpierw trzeba przeczytać KOD JAK NAPISANO: przy tej deklaracji "
                 "(`pojemnosc_` zadeklarowana PRZED `dane_`) kolejność jest POPRAWNA i żadne "
                 "ostrzeżenie nie dotyczy tego kodu — losowy rozmiar musiałby pochodzić z INNEJ "
                 "klasy, w której kolejność deklaracji i lista inicjalizacyjna się rozmijają. "
                 "Wariant błędny to:\n"
                 "  std::vector<int> dane_;\n  int pojemnosc_;\n"
                 "i wtedy `dane_(pojemnosc_)` czyta NIEZAINICJALIZOWANĄ składową — wartość jest "
                 "nieokreślona (ŚMIECI, PRZED gotowością), a wektor dostaje losowy rozmiar. "
                 "Rozwiązanie: ustawić pola w kolejności ich DEKLARACJI (albo zmienić kolejność "
                 "deklaracji tak, by zależała tylko od pól już gotowych) i włączyć OSTRZEŻENIE "
                 "`-Wreorder` (wskazuje tę rozbieżność REORDER). Zasada ogólna: na liście "
                 "inicjalizacyjnej wolno używać wyłącznie pól już zainicjalizowanych — czyli "
                 "tych zadeklarowanych wcześniej. Warto też używać inicjalizacji w miejscu "
                 "deklaracji (`int pojemnosc_ = 0;`) i czytać ostrzeżenia jako błędy "
                 "(`-Werror=reorder`)."
             ),
             expect="Pola inicjalizują się w kolejności deklaracji, nie listy; użycie "
                    "niezainicjalizowanego pola daje śmieci — -Wreorder.")
]


def fill() -> None:
    register(_T)
