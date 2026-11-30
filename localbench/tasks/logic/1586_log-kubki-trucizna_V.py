# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-kubki-trucizna
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=reviewed_answerable
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""log-kubki-trucizna — Logika: trzy etykiety, wszystkie fałszywe (bardzo trudne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="log-kubki-trucizna", domain="logika", level=5,
             title="Logika: trzy etykiety, wszystkie fałszywe (bardzo trudne)",
             prompt=("Masz trzy pudełka: „jabłka”, „gruszki”, „jabłka i gruszki”. Każda etykieta "
                     "kłamie. Wolno ci wyjąć dokładnie jeden owoc z jednego pudełka (bez "
                     "zaglądania) i na tej podstawie odtworzyć właściwą zawartość wszystkich "
                     "trzech. Które pudełko wybierasz i dlaczego tylko ono daje pewność?"),
             max_tokens=550,
             evaluator=must_have([
                 # etykieta jest w treści — wymagamy WNIOSKU z niej płynącego
                 [["etykietą mieszan", "z etykietą mieszan", "pudelko mieszan",
                   "pudełko mieszan", "mieszane etykiet"]],
                 [["żadna etykieta nie", "zadna etykieta nie", "każda etykieta jest fałsz",
                   "kazda etykieta jest falsz", "wszystkie etykiety klamia",
                   "wszystkie etykiety są fałsz", "wszystkie etykiety sa falsz"]],
                 # warstwa wnioskowania: dlaczego to jedyne pewne pudełko
                 [["jeden gatunek", "tylko jeden rodzaj", "pojedyncz", "nie może być mieszan",
                   "musi być jednorodn", "jednorodn"]],
                 [["dedukcj", "jednoznaczn", "definitywn", "wiem który", "od razu wiadomo",
                   "pewność", "pewny"]],
             ]),
             expect="""Z pudełka „jabłka i gruszki” (jego etykieta jest fałszywa, więc zawiera wyłącznie jeden gatunek). Wyciągnięty owoc mówi, co tam NAPRAWDĘ jest — jeśli jabłko, to pudełko ma same jabłka. Z pudełek „jabłka” i „gruszki” nie da się wnioskować, bo mogą zawierać mieszankę.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: etykietą mieszan, z etykietą mieszan, pudelko mieszan, pudełko mieszan, mieszane etykiet, żadna etykieta nie, zadna etykieta nie, każda etykieta jest fałsz, kazda etykieta jest falsz, wszystkie etykiety klamia, wszystkie etykiety są fałsz, wszystkie etykiety sa falsz, dedukcj, jedno.""",
             solution='Wyciągam owoc z pudełka z ETYKIETĄ MIESZANĄ („jabłka i gruszki”). KAŻDA ETYKIETA JEST FAŁSZYWA, więc w tym pudełku musi być JEDEN GATUNEK — wyciągnięty owoc mówi który. Jeśli jabłko, to pudełko ma same jabłka; wtedy pudełko „gruszki” nie może mieć gruszek ani jabłek, więc ma mieszane, a „jabłka” ma gruszki. DEDUKCJA jest JEDNOZNACZNA — dlatego to jedyne pudełko dające PEWNOŚĆ.')
]


def fill() -> None:
    register(_T)
