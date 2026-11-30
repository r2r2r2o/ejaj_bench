# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-u-liczba-a-lancuch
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
"""json-u-liczba-a-lancuch — JSON: walidacja odróżnia liczbę od łańcucha (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key='json-u-liczba-a-lancuch', domain='json',
             level=6,
             tags=[],
             title='JSON: walidacja odróżnia liczbę od łańcucha (U)',
             prompt='Schemat dopuszcza pole identyfikatora jako liczbę albo łańcuch. Klient wysyła identyfikator w cudzysłowach, a serwer odrzuca go jako niepoprawny. Gdzie jest błąd i jak zaprojektować kontrakt?',
             max_tokens=1100,
             # F0485: łańcuch spełniający dozwoloną gałąź unii jest poprawny —
             # odrzuca go IMPLEMENTACJA niezgodna z własnym schematem, nie klient.
             evaluator=reject_specific_claim(must_have([
                 ['typ', 'typow'],
                 ['alternatyw', 'dwa różne typy', 'dwa rozne typy', 'uatrakcyjni'],
                 ['integer', 'number', 'traci precyzji', 'nie prowadzi zer'],
                 ['jeden typ', 'normalizacja', 'jednoznaczn', 'wybrać jeden'],
                 ['implementacj', 'nie respektuje', 'nie honoruje', 'niezgodna',
                  'kod serwera', 'walidator', 'po stronie serwera'],
             ]), ["slusznie odrzuca", "slusznie z punktu widzenia",
                   "blad jest w kontrakcie", "poprawnie odrzuca",
                   "ma prawo odrzucic", "moze odrzucic"]),
             solution='Błąd jest w IMPLEMENTACJI serwera, nie w kliencie ani w samym pomyśle unii: schemat z alternatywą „liczba ALBO łańcuch” DOPUSZCZA obie gałęzie, więc łańcuch w cudzysłowach spełnia kontrakt i serwer NIE MA PRAWA go odrzucać — jego walidator jest NIEZGODNY z własnym schematem (akceptuje tylko LICZBY). Najpierw rozdziel trzy warstwy: schemat (co wolno), implementację (co kod robi) i reguły biznesowe (co ma sens). Poprawne rozwiązanie: wybrać JEDEN TYP w kontrakcie i trzymać się go wszędzie. Dla identyfikatorów praktyka mówi: ŁAŃCUCH, bo nie traci precyzji przy dużych wartościach i nie prowadzi zer. Wtedy walidacja jest jednoznaczna, a klient nie ma wątpliwości. Jeśli zgodność ze starymi klientami jest wymagana, normalizacja należy do jednej warstwy (wejściowej), a nie do każdego endpointu z osobna.', expect="""Błąd jest w IMPLEMENTACJI serwera, nie w kliencie ani w samym pomyśle unii: schemat z alternatywą „liczba ALBO łańcuch” DOPUSZCZA obie gałęzie, więc łańcuch w cudzysłowach spełnia kontrakt i serwer NIE MA PRAWA go odrzucać — jego walidator jest NIEZGODNY z własnym schematem (akceptuje tylko LICZBY). Najpierw rozdziel trzy warstwy: schemat (co wolno), implementację (co kod robi) i reguły biznesowe (co ma sens). Poprawne rozwiązanie: wybrać JEDEN TYP w kontrakcie i trzymać się go wszędzie. Dla identyfikatorów praktyka mówi: ŁAŃCUCH, bo nie traci precyzji przy dużych wartościach i nie prowadzi zer. Wtedy walidacja jest jednoznaczna, a klient nie ma wątpliwości. Jeśli zgodność ze starymi klientami jest wymagana, normalizacja należy do jednej warstwy (wejściowej), a nie do każdego endpointu z osobna.""")
]


def fill() -> None:
    register(_T)
