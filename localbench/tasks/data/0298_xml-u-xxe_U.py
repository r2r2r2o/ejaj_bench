# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=xml-u-xxe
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
"""xml-u-xxe — XML: diagnoza podatności parsera (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="xml-u-xxe", domain="xml", level=6, tags=["statyczna"],
             title="XML: diagnoza podatności parsera (ultra hard)",
             prompt=(
                 "Zespół zgłasza: „aplikacja przyjmuje XML od użytkownika i po wgraniu "
                 "pewnego pliku w odpowiedzi pojawiła się zawartość pliku konfiguracyjnego "
                 "serwera”. Parser ma włączone DTD.\n"
                 "Zdiagnozuj: (a) jak nazywa się klasa ataku, (b) przez jaki element "
                 "dokumentu XML następuje wstrzyknięcie, (c) jakiej dyrektywy użyto, "
                 "(d) jaka jedna zmiana w konfiguracji parsera zamyka całą klasę, "
                 "(e) dlaczego to nie jest to samo, co atak na pamięć przez rekurencyjne "
                 "definicje."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["xxe", "external entit", "encj"],
                 ["doctype", "dtd"],
                 ["system", "file:", "z zewnątrz", "zewnętrzn", "zewnetrzn"],
                 ["disallow-doctype-decl", "resolve_entities=false", "resolve_entities = false",
                  "wyłącz dtd", "wylacz dtd", "zakaz dtd", "wyłączyć dtd"],
                 ["billion laughs", "ekspansj", "wybuch pamięci", "wybuch pamieci", "dos"],
                 ["nie da się", "nie mozna", "wyłączenie encji", "wylaczenie encji", "to samo lekarstwo"],
             ]),
             solution=(
                 '(a) XXE — XML External Entity. (b) Wstrzyknięcie idzie przez encję '
                 'zdefiniowaną w DTD wewnętrznym dokumentu (`<!ENTITY ... SYSTEM "...">`), '
                 'którą parser podstawia w treści. (c) Użyto dyrektywy SYSTEM wskazującej '
                 'na plik lokalny — parser wczytał go i wstawił do dokumentu. '
                 '(d) Jedna zmiana: wyłączenie przetwarzania DTD '
                 '(`disallow-doctype-decl = true` w Javie, `resolve_entities=False` w lxml) '
                 '— bez DTD nie ma definicji encji. (e) Rekurencyjne encje wewnętrzne '
                 '(billion laughs) to atak na pamięć (DoS), a XXE to wyciek danych; '
                 'oba znikają po wyłączeniu encji — nie da się ich rozróżnić po objawie '
                 '"aplikacja się zawiesiła", dlatego blokuje się całą klasę.'
             ),
             expect="""XXE: encja SYSTEM w DTD wstawia plik do dokumentu; wyłączyć DTD.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: billion laughs, ekspansj, wybuch pamięci, wybuch pamieci, dos, nie mozna, wyłączenie encji, wylaczenie encji, to samo lekarstwo.""")
]


def fill() -> None:
    register(_T)
