# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-u-persystencja-struktur
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""ds-u-persystencja-struktur — Struktury: zapis stanu struktury i odtwarzanie po restarcie

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ds-u-persystencja-struktur", domain="struktury_danych", level=6,
             title="Struktury: zapis stanu struktury i odtwarzanie po restarcie",
             prompt=(
                 "Aplikacja trzyma w pamięci dużą strukturę i musi ją odtworzyć po restarcie bez "
                 "długiego przestoju. Opisz, jak zapisywać i odtwarzać stan oraz na co uważać przy "
                 "zmianach formatu."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["serializacj", "zapis", "format", "kodowan", "kodowanie"],
                 ["wersj", "numer", "zgodnośc", "zgodnosc", "migracj"],
                 ["migawk", "snapshot", "punkt", "okresow", "przyrost", "przyrostow", "delta"],
                 ["odtworzen", "odtworzy", "wczytan", "ładowan", "ladowan", "start"],
                 ["integralnośc", "integralnos", "suma kontroln", "sprawdzen", "weryfikacj"],
             ]),
             solution=(
                 "ZAPIS stanu: SERIALIZACJA do stabilnego FORMATU (binarnego lub tekstowego) z "
                 "numerem WERSJI na początku; przy dużych strukturach nie zapisuje się całości za "
                 "każdym razem, lecz MIGAWKĘ (SNAPSHOT) co jakiś czas plus PRZYROST/DELTĘ zmian "
                 "między nimi. ODTWORZENIE: wczytanie migawki i dogranie delty, z WERYFIKACJĄ "
                 "INTEGRALNOŚCI (SUMA KONTROLNA) po każdym etapie. ZMIANY FORMATU: nowe pola "
                 "tylko z wartością domyślną, MIGRACJA ze starej WERSJI przy wczytaniu, testy "
                 "zgodności na plikach z poprzednich wydań. Uwagi praktyczne: zapisywać do pliku "
                 "tymczasowego i podmieniać atomowo (żeby restart w trakcie nie zostawił "
                 "połowy), rozważyć zapis z okresowym wymuszaniem na nośnik oraz LIMIT czasu "
                 "STARTU — jeśli odtwarzanie trwa zbyt długo, migawki są za rzadkie."
             ),
             expect="Serializacja z wersją, migawka plus delta, weryfikacja sumy kontrolnej, migracje przy wczytaniu, zapis atomowy.")
]


def fill() -> None:
    register(_T)
