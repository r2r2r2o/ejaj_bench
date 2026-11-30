# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dane-v-srednia-z-nierownych-okresow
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
"""dane-v-srednia-z-nierownych-okresow — Dane: średnia dobowa z nierównych przedziałów (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="dane-v-srednia-z-nierownych-okresow", domain="dane",
             level=5,
             title="Dane: średnia dobowa z nierównych przedziałów (V)",
             prompt=(
                 "Masz logi zmian sprzedaży dla dwóch sklepów, ale każdy wpis obejmuje inny "
                 "przedział czasu (od 1 do 9 godzin) i podaje tylko sumę sprzedaży w tym "
                 "przedziale. Zespół policzył „średnią sprzedaż” jako średnią z tych sum "
                 "i wnioskuje, że sklep A sprzedaje więcej. Sklep A ma jednak mniej wpisów, "
                 "a każdy obejmuje krótszy czas. Jak policzyć poprawnie i dlaczego obecny wynik "
                 "jest mylący?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["na godzin", "za godzin", "na jednostk", "tempo", "stawk", "prędkoś", "predkos"],
                 ["suma czas", "łączny czas", "laczny czas", "czasu trwania", "godzin"],
                 ["ważon", "wazon", "wag"],
                 ["dłuższ", "dluzsz", "krótsz", "krotsz", "większ", "wieksz", "mniej wpisów",
                  "mniej wpisow"],
                 ["iloraz", "dziel", "podziel", "stosunek", "proporcj"],
             ]),
             solution=(
                 "Trzeba policzyć TEMPO, czyli sprzedaż NA JEDNOSTKĘ CZASU, a nie średnią z sum. "
                 "Poprawnie: zsumować sprzedaż wszystkich wpisów sklepu i podzielić przez ŁĄCZNY "
                 "CZAS trwania tych wpisów (suma godzin) — dopiero taki ILORAZ jest porównywalny "
                 "między sklepami. Obecny wynik jest mylący z dwóch powodów. Po pierwsze, "
                 "sumy obejmują różne PRZEDZIAŁY: wpis za 9 godzin ma z definicji większą sumę "
                 "niż wpis za godzinę, więc sklep z DŁUŻSZYMI wpisami wypada lepiej, choć wcale "
                 "nie sprzedaje szybciej. Po drugie, sklep A ma MNIEJ WPISÓW, więc jego wynik "
                 "jest bardziej podatny na przypadek — średnia z kilku liczb jest niestabilna. "
                 "Liczenie średniej z sum to w istocie średnia WAŻONA, w której każdy wpis ma "
                 "wagę proporcjonalną do swojego czasu, ale ukrytą i niekontrolowaną: jeśli "
                 "długie wpisy przypadają na godziny szczytu, wynik jest zawyżony. Właściwa "
                 "metoda to suma/suma_czasu (albo średnia z temp per wpis, jeśli wpisy są "
                 "porównywalne), a przy porównaniu sklepów trzeba jeszcze sprawdzić, czy wpisy "
                 "pokrywają te same pory dnia i dni tygodnia. Reguła: zanim porównasz sumy, "
                 "sprawdź, czy mianowniki są takie same."
             ),
             expect="""Liczyć tempo (suma / łączny czas), a nie średnią z sum; dłuższe wpisy zawyżają.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: ważon, wazon, wag, iloraz, dziel, podziel, stosunek, proporcj.""")
]


def fill() -> None:
    register(_T)
