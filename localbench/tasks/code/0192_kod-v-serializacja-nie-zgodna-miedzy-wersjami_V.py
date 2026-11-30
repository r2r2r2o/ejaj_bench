# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kod-v-serializacja-nie-zgodna-miedzy-wersjami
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
"""kod-v-serializacja-nie-zgodna-miedzy-wersjami — Kod: nowa wersja czyta dane starej i gubi pola (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kod-v-serializacja-nie-zgodna-miedzy-wersjami", domain="kod", level=5,
             tags=["edge"],
             title="Kod: nowa wersja czyta dane starej i gubi pola (V)",
             prompt=(
                 "Usługa zapisuje dane jako JSON do kolejki. Nowa wersja dodała pole wymagane i "
                 "zaczęła odrzucać komunikaty ze starej wersji, choć obie działają jednocześnie "
                 "podczas wdrożenia. Wyjaśnij, na czym polega błąd w projekcie kontraktu, i jak "
                 "go naprawić."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["kompatybiln wstecz", "kompatybiln", "zgodnoś wstecz", "zgodnos wstecz",
                  "zgodn w obie stron", "zgodn w dwie stron"],
                 ["opcjonaln", "wartością domyśln", "wartoscia domysln", "domyśln", "domysln", "null"],
                 ["ignoruj", "nieznane pola", "nieznan", "toleranc", "dodatkowe pola", "dodatkow"],
                 ["schemaVersion", "numer wersji", "nazwa tematu", "v2", "wersjonowan", "wersjonowanie"],
                 ["okres przejściow", "okres przejsciow", "zaostrz", "dopiero po", "wszyscy producenci",
                  "wdrożeniu zatrzymującym", "wdrozeniu zatrzymujacym"],
             ]),
             solution=(
                 "Błąd: nowe pole zostało oznaczone jako WYMAGANE, więc kontrakt przestał być "
                 "KOMPATYBILNY WSTECZ — stara wersja go nie wysyła, a nowa odrzuca komunikat. "
                 "Podczas wdrożenia obie WERSJE działają JEDNOCZEŚNIE (ruch idzie na oba pule), "
                 "więc kontrakt musi być zgodny w obie strony. Poprawki: pole musi być "
                 "OPCJONALNE z WARTOŚCIĄ DOMYŚLNĄ (albo `NULL` obsłużonym jawnie), a nie "
                 "wymagane; nieznane pola trzeba IGNOROWAĆ, nie odrzucać (tolerancja na "
                 "rozszerzenia); WALIDACJĘ stawiać na tym, co naprawdę konieczne, i dopiero po "
                 "okresie przejściowym zaostrzać. WERSJONOWANIE: nazwa tematu/kontraktu z "
                 "wersją (`...v2`) albo pole `schemaVersion`; reguła — nowe pole najpierw "
                 "opcjonalne, po przejściu wszystkich producentów można je uczynić wymaganym. "
                 "Nigdy odwrotnie: „dodam wymagane pole i wszyscy się dostosują” działa tylko "
                 "przy wdrożeniu zatrzymującym cały ruch."
             ),
             expect="""Pole wymagane łamie zgodność wstecz; powinno być opcjonalne z domyślną wartością, nieznane pola ignorowane, kontrakt wersjonowany.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kompatybiln wstecz, kompatybiln, zgodnoś wstecz, zgodnos wstecz, zgodn w obie stron, zgodn w dwie stron, okres przejściow, okres przejsciow, zaostrz, dopiero po, wszyscy producenci, wdrożeniu zatrzymującym, wdrozeniu zatrzymujacym.""")
]


def fill() -> None:
    register(_T)
