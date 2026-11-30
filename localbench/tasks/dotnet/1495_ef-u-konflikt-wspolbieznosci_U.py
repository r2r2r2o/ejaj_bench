# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ef-u-konflikt-wspolbieznosci
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=bazy_orm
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
"""ef-u-konflikt-wspolbieznosci — EF Core: zapis cicho nadpisuje cudzą zmianę (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ef-u-konflikt-wspolbieznosci", domain="entityframework",
             level=6, tags=["statyczna"],
             title="EF Core: zapis cicho nadpisuje cudzą zmianę (U)",
             # F0406: scenariusz wymaga JAWNEGO mechanizmu wciągającego starą cenę
             # do SET — tu Update() na ODŁĄCZONEJ encji. Śledzona encja wysłałaby
             # tylko opis (poziom właściwości vs snapshot).
             prompt=(
                 "Dwie sesje użytkownika edytują ten sam produkt. Pierwsza zmienia cenę. "
                 "Druga — po zapisie pierwszej, ale mając w pamięci stare dane — zmienia "
                 "opis i zapisuje encję ODŁĄCZONĄ od kontekstu (np. zmapowaną z DTO) metodą "
                 "`Update`. Po drugim zapisie cena wraca do starej wartości. W bazie nie ma "
                 "żadnej kolumny wersji. Wyjaśnij, dlaczego EF Core na to pozwolił, i podaj poprawkę."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["ostatni zapis", "last write", "last-write", "nadpis", "nadpisuj"],
                 ["wszystkie zmienion", "wszystkie zmienione", "śledzon", "sledzon", "odczytan",
                  "cały obiekt", "caly obiekt", "pełny obiekt", "wszystkie właściwości",
                  "wszystkie wlasciwosci", "jako modified", "jako zmodyfikowane",
                  "odłączon", "odlaczon", "detached", "snapshot", "migawk",
                  "poziomie właściwości", "poziomie wlasciwosci"],
                 ["concurrency token", "token współbieżn", "token wspolbiezn", "rowversion",
                  "xmin", "znacznik wersj", "kolumn"],
                 ["dbupdateconcurrencyexception", "concurrencyexception", "wyjątek współbieżn",
                  "wyjatek wspolbiezn", "konflikt"],
                 ["dbupdateconcurrencyexception", "dbupdateconcurrencyexception", "obsłuż", "obsluz",
                  "ponów", "ponow", "odśwież", "odswiez"],
                 ["nie trafiłaby do set", "nie trafia do set", "nie trafiają do set",
                  "ze snapshotem", "z migawką", "z migawka",
                  "porównuje ze snapshotem", "nie oznacza niezmienionych"],
             ]),
             solution=(
                 "Domyślne śledzenie porównuje wartości ze SNAPSHOTEM na POZIOMIE WŁAŚCIWOŚCI "
                 "— niezmieniona lokalnie cena śledzonej encji NIE trafiłaby do SET. Ale "
                 "`Update()` na ODŁĄCZONEJ encji oznacza WSZYSTKIE właściwości jako Modified, "
                 "więc UPDATE niesie też starą cenę z pamięci i nadpisuje nową („OSTATNI ZAPIS "
                 "WYGRYWA”) — a bez znacznika wersji nie ma czym wykryć konfliktu. Stąd „cena "
                 "wraca do starej”. Poprawka: dodać CONCURRENCY TOKEN — kolumnę `rowversion` "
                 "(SQL Server) albo `xmin` (PostgreSQL) jako `IsConcurrencyToken()`. Wtedy "
                 "`UPDATE` dostaje warunek `WHERE wersja = @stara`; jeśli wiersz się zmienił, "
                 "zapis modyfikuje 0 wierszy i EF rzuca `DbUpdateConcurrencyException`. Kluczowe "
                 "jest to, co zrobisz z tym WYJĄTKIEM: trzeba go OBSŁUŻYĆ — ODCZYTAĆ świeże "
                 "dane, pokazać użytkownikowi konflikt, ewentualnie PONOWIĆ operację na nowych "
                 "wartościach. Alternatywa: zamiast `Update()` dociągnąć encję do kontekstu "
                 "i zmienić tylko opis — wtedy cena nie trafia do SET."
             ),
             expect="""Update() na odłączonej encji = wszystko Modified (last write wins); śledzona wysłałaby tylko opis; dodać rowversion/xmin, obsłużyć DbUpdateConcurrencyException i odświeżyć dane.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie trafiłaby do set, nie trafia do set, nie trafiają do set, ze snapshotem, z migawką, z migawka, porównuje ze snapshotem, nie oznacza niezmienionych.""")
]


def fill() -> None:
    register(_T)
