# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-h-null-a-brak-klucza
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
"""json-h-null-a-brak-klucza — JSON: null a brak klucza (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='json-h-null-a-brak-klucza', domain='json', level=4, tags=["edge"],
             title='JSON: null a brak klucza (H)',
             prompt='W API pole „wiek” raz przychodzi jako null, raz go nie ma. Jaka jest różnica dla klienta i jak odróżnić „nie wiem” od „nie podano”?',
             max_tokens=900,
             evaluator=must_have([
                 ['świadomie wstawił', 'swiadomie wstawil', 'pole jest', 'pola jest'],
                 ['brak klucza', 'klucza nie ma', 'nieobecn', 'absent'],
                 ['obecność klucza', 'obecnosc klucza', 'osobno od wartości', 'osobno od wartosci'],
                 ['trzeci stan', 'trzy stany', 'trzecia wartoś', 'trzecia wartosc', 'obecnos'],
             ]),
             solution='To dwa RÓŻNE stany i JSON je rozróżnia. „wiek”: null znaczy „pole JEST, ale wartość jest pusta/nieznana” — klient widzi, że producent świadomie wstawił null. BRAK KLUCZA znaczy „pole nie istnieje” — nie ma go w ogóle, więc to inna informacja (np. stary klient, inna wersja API, pole nie dotyczy tego zasobu). W kodzie trzeba to odróżnić jawnie, bo większość maszyn deserializacji spłaszcza oba przypadki do „wartości domyślnej”, a wtedy informacja ginie. Praktyka: sprawdzaj OBECNOŚĆ klucza osobno od wartości; w API dokumentuj, że null znaczy „nieznane”, a brak „nie dotyczy”; jeśli potrzebujesz trzeciego stanu w schemacie, użyj pola z jawną wartością.',
             expect="""null = klucz jest, wartość nieznana; brak klucza = pola nie ma. Sprawdzaj obecność osobno od wartości (albo trzeci stan w schemacie).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: świadomie wstawił, swiadomie wstawil, pole jest, pola jest.""")
]


def fill() -> None:
    register(_T)
