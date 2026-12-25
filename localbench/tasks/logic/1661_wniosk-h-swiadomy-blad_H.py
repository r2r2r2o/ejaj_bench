# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-h-swiadomy-blad
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=false
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""wniosk-h-swiadomy-blad — Wnioskowanie: błąd świadka a prawda (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key='wniosk-h-swiadomy-blad', domain='wnioskowanie', level=4, tags=["edge"],
             title='Wnioskowanie: błąd świadka a prawda (H)',
             prompt='Świadek zeznaje z 90% pewnością, ale wiadomo, że w 5% przypadków myli się w kierunku, który zawsze sprzyja oskarżonemu. Czy te dane wystarczą, by uznać zeznanie za mocny dowód? Uzasadnij i wskaż, jakich informacji ewentualnie brakuje.',
             max_tokens=900,
             evaluator=reject_specific_claim(must_have([
                 ['nie da się', 'nie da sie', 'nie można ustalić', 'nie mozna ustalic', 'za mało danych', 'za malo danych'],
                 ['jednostronn', 'stronnicz'],
                 ['warunkow', 'stosunek wiarygodności', 'stosunek wiarygodnosci', 'likelihood', 'hipotez'],
                 ['kalibrac', 'skalibrowan', 'częstoś', 'czestos', 'prior'],
             ]), [r"jednostronny blad oznacza,? ze zeznanie[^.]{0,45}bezwartosciowe"]),
             solution='Nie da się rozstrzygnąć z samych danych. Jednostronny kierunek błędu nie oznacza braku informacji. Potrzebne są warunkowe prawdopodobieństwa zeznania przy winie i niewinności, by obliczyć stosunek wiarygodności; do oceny prawdopodobieństwa winy potrzebna jest też częstość wyjściowa. Deklarowane 90% pewności nie musi być skalibrowaną trafnością. Przykład: wśród 500 niewinnych wszyscy otrzymują korzystne zeznanie, a wśród 500 winnych otrzymuje je 50; wszystkie 50 błędów sprzyja oskarżonemu i stanowi 5% ogółu. Stosunek wiarygodności na korzyść niewinności wynosi tu 1 / 0,1 = 10, choć istnieje jednostronny błąd.',
             expect="""Nie da się ustalić siły dowodu: potrzebne są prawdopodobieństwa warunkowe i interpretacja pewności; jednostronny błąd sam nie oznacza braku informacji.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kalibrac, skalibrowan, częstoś, czestos, prior.""")
]


def fill() -> None:
    register(_T)
