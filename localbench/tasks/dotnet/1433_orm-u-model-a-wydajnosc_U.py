# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=orm-u-model-a-wydajnosc
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=bazy_orm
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
"""orm-u-model-a-wydajnosc — ORM: model wygodny w kodzie jest wolny w zapytaniach

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-u-model-a-wydajnosc", domain="orm", level=6,
             tags=["statyczna"],
             title="ORM: model wygodny w kodzie jest wolny w zapytaniach",
             prompt=(
                 "Model obiektowy jest czytelny, ale raporty działają wolno, a zapytania generowane "
                 "przez warstwę są nieefektywne. Opisz, gdzie postawić granicę i jakie "
                 "rozwiązania stosować."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["oddziel", "rozdziel", "granic", "warstw", "osobn", "nie zgina", "nie zginaj"],
                 ["zapytań", "zapytan", "sql", "native", "ręczn", "reczn", "widok", "procedur"],
                 ["projekcj", "dto", "model odczytu", "tylko potrzebn", "tylko potrzebne", "kolumn"],
                 ["mapowan", "mapowac", "wynik", "rezultat", "przypisan", "konwersj"],
                 ["pomiar", "plan", "profil", "czas", "wąskie gardło", "waskie gardlo", "mierzenie"],
             ]),
             solution=(
                 "Granica: model obiektowy ma służyć ZAPISOWI i regułom, a nie RAPORTOM. Tam, "
                 "gdzie warstwa generuje nieefektywne ZAPYTANIA, trzeba zejść niżej: WIDOK, "
                 "zapytanie NATIVE/ RĘCZNE, PROCEDURA — i zmapować WYNIK na DTO. To nie jest "
                 "zdrada wzorca, tylko świadome oddzielenie ścieżki odczytu od ścieżki zapisu. "
                 "Zasady: (1) nie zginać MODELU pod raporty — to psuje reguły i czytelność; (2) "
                 "stosować PROJEKCJE z tylko POTRZEBNYMI KOLUMNami; (3) mierzyć: PLAN zapytania i "
                 "CZAS, bo „wolno” bywa skutkiem N+1, braku indeksu albo pobrania całego grafu; "
                 "(4) wyniki zapytań mapować jawnie, bo automatyczne przypisanie przy złożonych "
                 "kształtach bywa błędne. Kompromis: więcej kodu i dwóch modeli zamiast jednego, "
                 "ale w zamian przewidywalna wydajność i model, który nadal wyraża reguły. "
                 "Kolejność działań: najpierw POMIAR i indeksy, potem zapytania ręczne, a "
                 "przebudowa modelu na końcu."
             ),
             expect="Oddzielić ścieżkę odczytu od modelu; widoki i zapytania ręczne z mapowaniem na DTO, miarą jest plan i czas.")
]


def fill() -> None:
    register(_T)
