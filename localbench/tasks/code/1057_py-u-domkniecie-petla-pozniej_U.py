# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=py-u-domkniecie-petla-pozniej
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""py-u-domkniecie-petla-pozniej — Python: domknięcie pamięta zmienną, nie wartość (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
import functools

_T: list[Task] = [
    Task(key="py-u-domkniecie-petla-pozniej", domain="python", level=6,
             tags=["edge"],
             title="Python: domknięcie pamięta zmienną, nie wartość (U)",
             prompt=(
                 "Poniższy kod tworzy listę pięciu funkcji, a każda po wywołaniu zwraca 4:\n"
                 "`fs = [lambda: i for i in range(5)]`, `print([f() for f in fs])`.\n"
                 "Wyjaśnij dokładnie, dlaczego wszystkie zwracają 4, dlaczego dodanie `i = i` "
                 "w lambdzie to naprawia, i dlaczego domyślna lista `[]` jako argument jest "
                 "osobną pułapką. Podaj poprawne rozwiązania i ich wady."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["późne wiązanie", "pozne wiazanie", "late binding", "późnym wiązaniu",
                  "poznym wiazaniu", "domknięc", "domkniec"],
                 ["zakres", "scope", "komórk", "komork", "referencj", "wskazuj", "odwołuj", "odwoluj"],
                 # F0414: domyślny argument WIĄŻE referencję do obiektu obliczonego
                 # przy definicji — nie kopiuje wartości; `defaultdict` nie jest
                 # naprawą domknięcia, więc nie punktuje jako alternatywa.
                 ["obliczany od razu", "obliczana od razu", "przy tworzeniu", "w chwili tworzenia",
                  "wiąże referencj", "wiaze referencj", "zapamiętuje referencj",
                  "zapamietuje referencj", "zamraża", "zamraza"],
                 ["mutable", "mutowal", "współdziel", "wspoldziel", "ta sama lista",
                  "między wywołaniami", "miedzy wywolaniami"],
                 ["partial", "fabryk", "factory"],
             ]),
             solution=(
                 "Wszystkie lambdy dzielą JEDNĄ zmienną `i` z pętli — to PÓŹNE WIĄZANIE "
                 "(late binding): DOMKNIĘCIE zapamiętuje ZAKRES i zmienną, a nie jej wartość, "
                 "więc wszystkie widzą `i` po zakończeniu pętli, czyli 4. `lambda i=i: i` tworzy "
                 "DOMYŚLNY ARGUMENT, który jest obliczany od razu przy tworzeniu funkcji — każda "
                 "lambda WIĄŻE referencję do obiektu obliczonego w chwili definicji (dla "
                 "niemutowalnych liczb działa to jak zamrożenie wartości), dlatego działa. "
                 "Osobna pułapka: domyślna lista w nagłówku funkcji, np. `def f(x=[])`, jest "
                 "MUTOWALNA i współdzielona między wywołaniami — to TEN SAM obiekt, nie kopia, "
                 "więc zmiany przeżywają między wezwaniami, co rzadko jest tym, czego się chce. "
                 "Inne poprawne wyjścia: `functools.partial`, FABRYKA funkcji (funkcja, która "
                 "zwraca lambdę z parametrem `i`) albo lista gotowych wyników. Wadą `i = i` jest "
                 "zaszycie wartości w sygnaturze (gorzej się testuje); fabryka jest czytelniejsza, "
                 "ale dłuższa."
             ),
             expect="""Późne wiązanie: lambda pamięta zmienną i ze wspólnego zakresu (4); i=i wiąże referencję obliczoną przy definicji; domyślna lista jest mutowalna i współdzielona.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: partial, fabryk, factory.""")
]


def fill() -> None:
    register(_T)
