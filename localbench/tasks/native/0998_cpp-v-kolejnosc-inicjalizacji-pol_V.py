"""cpp-v-kolejnosc-inicjalizacji-pol — C++: lista inicjalizacyjna w złej kolejności (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cpp-v-kolejnosc-inicjalizacji-pol", domain="cpp",
             difficulty=4,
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
