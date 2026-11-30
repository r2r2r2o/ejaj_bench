# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=olap-v-filtr-przed-agregacja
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
"""olap-v-filtr-przed-agregacja — OLAP: WHERE vs HAVING i kolejność (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="olap-v-filtr-przed-agregacja", domain="olap", level=5, tags=["statyczna"],
             title="OLAP: WHERE vs HAVING i kolejność (very hard)",
             prompt=(
                 "Zapytanie: `SELECT kraj, SUM(kwota) FROM sprzedaz WHERE rok = 2024 "
                 "GROUP BY kraj HAVING SUM(kwota) > 1000`.\n"
                 "a) W której kolejności silnik je wykonuje i co to znaczy dla wydajności?\n"
                 "b) Co się stanie, jeśli warunek roku przeniesiesz do HAVING?\n"
                 "c) Dlaczego `HAVING kraj = 'PL'` jest złym pomysłem?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["where", "przed grupowaniem", "przed grupowan"],
                 ["having", "po grupowaniu", "po grupowan"],
                 ["nie może", "nie wolno", "błąd", "nie działa", "agregat"],
                 ["szybsz", "szybciej", "wydajniej", "mniej wierszy", "redukuj", "mniej danych"],
                 ["indeks", "sargable", "predykat"],
             ]),
             solution=(
                 'a) Silnik robi WHERE (filtrowanie wierszy) → GROUP BY → HAVING (filtrowanie '
                 'grup) → SELECT. WHERE działa przed grupowaniem, więc odrzuca wiersze '
                 'najwcześniej — dlatego jest SZYBSZY i może korzystać z indeksu.\n'
                 'b) Warunek roku w HAVING filtruje już zagregowane grupy — musiałbyś '
                 'dodać rok do GROUP BY, a i tak przetwarzasz wszystkie lata.\n'
                 'c) `HAVING kraj = ...` działa, ale niepotrzebnie — kraj nie jest '
                 'agregatem, więc należy do WHERE; w HAVING tracisz możliwość użycia '
                 'indeksu i czytelność.'
             ),
             expect="WHERE przed GROUP BY (szybciej, indeks), HAVING po; rok w HAVING = błąd/gorzej.")
]


def fill() -> None:
    register(_T)
