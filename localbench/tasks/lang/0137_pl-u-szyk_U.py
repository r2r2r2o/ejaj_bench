# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-u-szyk
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""pl-u-szyk — Polski: szyk a struktura temat–rema (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-u-szyk", domain="polski", level=6, tags=["statyczna"],
             title="Polski: szyk a struktura temat–rema (ultra hard)",
             prompt=(
                 "Cztery warianty tej samej treści różnią się kolejnością: podmiot, "
                 "okolicznik czasu, orzeczenie, dopełnienie.\n"
                 "a) Jak nazywa się para pojęć opisująca „informację znaną” i „informację "
                 "nową” w wypowiedzeniu?\n"
                 "b) Gdzie w zdaniu neutralnym (bez emfazy) stoi ta nowa informacja?\n"
                 "c) Jaką funkcję pełni przesunięcie elementu na inną pozycję?\n"
                 "d) Dlaczego w polskim kolejność jest swobodniejsza niż w angielskim?\n"
                 "e) Który wariant najlepiej odpowiada na pytanie „kto to zrobił?”"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["temat", "theme"],
                 ["rema", "rheme"],
                 ["na końcu", "na koncu", "pozycj finaln", "pozycja finaln"],
                 ["akcent", "nacisk", "focus", "kontrast"],
                 ["fleksj", "przypadk", "deklinacj", "końcówk", "koncowk"],
                 ["podmiot na końcu", "podmiot na koncu", "wykonawca na końcu",
                  "wykonawca na koncu"],
             ]),
             solution=(
                 'a) Para pojęć to TEMAT (informacja znana, dana z kontekstu) i REMAT '
                 '(informacja nowa, która jest celem wypowiedzi).\n'
                 'b) W zdaniu neutralnym remat stoi NA KOŃCU — polski ma tendencję do '
                 'stawiania nowej informacji w pozycji finalnej.\n'
                 'c) Przesunięcie elementu zmienia akcent informacyjny (focus): element '
                 'przeniesiony na koniec staje się rematem, a wysunięty na początek — '
                 'tematem albo elementem kontrastowanym.\n'
                 'd) Polski ma bogatą FLEKSJĘ (przypadki, końcówki), więc funkcje '
                 'gramatyczne nie zależą od pozycji — stąd swoboda szyku większa niż '
                 'w angielskim, gdzie szyk zastępuje przypadki.\n'
                 'e) Najlepszy jest wariant z podmiotem na końcu (wykonawca na końcu): skoro pytanie dotyczy '
                 'wykonawcy, to on jest rematem i powinien stać na końcu.'
             ),
             expect="Temat–rema; rema na końcu; akcent/focus; fleksja; podmiot na końcu.")
]


def fill() -> None:
    register(_T)
