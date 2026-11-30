# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wzorce-u-dekorator-zmienia-semantyke
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""wzorce-u-dekorator-zmienia-semantyke — Wzorce: dekorator, który zmienił umowę (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wzorce-u-dekorator-zmienia-semantyke", domain="wzorce",
             level=6,
             title="Wzorce: dekorator, który zmienił umowę (U)",
             prompt=(
                 "Do serwisu dodano dekorator cache’ujący wyniki. Testy jednostkowe przechodzą, "
                 "ale w produkcji pojawiły się błędy: część wywołań zwraca dane innego "
                 "użytkownika, a jedna metoda, która miała zwracać świeże dane, zwraca "
                 "nieaktualne. Wyjaśnij, jaki obowiązek dekoratora został złamany, i podaj dwie "
                 "poprawki."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["przezroczyst", "przezroczyst", "transparentn", "zachowuje umow", "ta sama umowa",
                  "kontrakt"],
                 ["argument", "klucz", "argumentów", "argumentow", "parametr"],
                 ["użytkownik", "uzytkownik", "kontekst", "tożsamoś", "tozsamos", "sesj"],
                 ["śwież", "swiez", "aktualn", "nie cache", "nie keszuj", "wyłącz", "wylacz"],
                 ["klucz", "klucz obejm", "kluczu", "rozszerz klucz", "rozszerz klucz"],
             ]),
             solution=(
                 "Dekorator MA BYĆ PRZEZROCZYSTY: ma dodawać zachowanie, nie zmieniać UMOWY "
                 "metody. Złamano to w dwóch miejscach. (1) KLUCZ cache pominął część "
                 "ARGUMENTÓW albo KONTEKST wywołania — typowo identyfikator UŻYTKOWNIKA albo "
                 "sesję — więc wywołanie z innymi danymi trafiło w cudzy wpis i zwróciło dane "
                 "innego użytkownika. To nie tylko błąd, ale i problem bezpieczeństwa. (2) Metoda "
                 "miała gwarantować ŚWIEŻE dane, a dekorator nałożył na nią cache bez wyjątku — "
                 "zmienił semantykę, której wołający mieli prawo oczekiwać. Poprawki: "
                 "(1) ROZSZERZYĆ KLUCZ o wszystko, co wpływa na wynik: wszystkie argumenty, "
                 "kontekst użytkownika, uprawnienia, wersję danych; (2) oznaczyć metody, które "
                 "NIE MOGĄ być cache’owane (atrybut, interfejs, osobny serwis), albo dać im "
                 "osobną ścieżkę omijającą dekorator; (3) dodać mechanizm unieważniania i TTL, "
                 "a przy danych wrażliwych — cache per użytkownik, nie globalny. Reguła ogólna: "
                 "dekorator (proxy, cache, log, retry) musi zachować UMOWĘ: te same wejścia → "
                 "ten sam wynik i te same efekty, chyba że umowa wprost mówi inaczej. Testy "
                 "przeszły, bo sprawdzały jedno wywołanie w jednym kontekście — cache zawsze "
                 "wygląda poprawnie, dopóki nie pojawi się drugi użytkownik."
             ),
             expect="Dekorator musi być przezroczysty: klucz pomijał użytkownika/kontekst i "
                    "cache’ował metodę wymagającą świeżości. Rozszerzyć klucz i wyłączyć cache.")
]


def fill() -> None:
    register(_T)
