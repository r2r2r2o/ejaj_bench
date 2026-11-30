# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ml-v-prog-decyzyjny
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
"""ml-v-prog-decyzyjny — ML: model zwraca prawdopodobieństwo, a system oczekuje decyzji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ml-v-prog-decyzyjny", domain="ml", level=5,
             tags=["statyczna"],
             title="ML: model zwraca prawdopodobieństwo, a system oczekuje decyzji",
             prompt=(
                 "Model podaje wartości ciągłe, a proces wymaga rozstrzygnięcia tak lub nie, "
                 "przy czym oba rodzaje pomyłek mają inną cenę. Wyjaśnij, jak dobrać wartość "
                 "graniczną i dlaczego przyjmowana bez namysłu zwykle zawodzi."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["koszt", "kary", "cena", "straty", "zysk", "asymetr"],
                 ["próg", "prog", "odcięc", "odciec", "punkt odciecia", "cut"],
                 ["domyśln", "domysln", "pół", "pol", "0,5", "założen", "zalozen"],
                 ["kalibracj", "prawdopodobieńst", "prawdopodobienst", "skala", "rzeczywist", "częstośc", "czestosc"],
             ]),
             solution=(
                 "Punkt odcięcia to DECYZJA biznesowa, nie własność modelu. Wybiera się go z "
                 "uwzględnieniem KOSZTÓW obu błędów: jeśli przeoczenie jest dziesięć razy "
                 "droższe niż fałszywy alarm, próg musi być niższy niż przy równowadze. "
                 "DOMYŚLNE pół jest dobre tylko wtedy, gdy oba błędy kosztują tyle samo i gdy "
                 "prawdopodobieństwa są KALIBROWANE — czyli wartość 0,7 naprawdę oznacza, że w "
                 "70% przypadków zdarzenie zachodzi. Bez kalibracji próg 0,5 nie ma "
                 "interpretacji. Postępowanie: policzyć macierz kosztów na zbiorze walidacyjnym "
                 "dla różnych progów, wybrać ten o najmniejszym oczekiwanym koszcie (albo "
                 "największym zysku), a przy niezbalansowaniu danych połączyć to z wagami klas. "
                 "Próg trzeba też przeglądać, bo zmienia się wraz z danymi."
             ),
             expect="Próg wynika z macierzy kosztów, nie z 0,5; kalibracja prawdopodobieństw i przegląd progu.")
]


def fill() -> None:
    register(_T)
