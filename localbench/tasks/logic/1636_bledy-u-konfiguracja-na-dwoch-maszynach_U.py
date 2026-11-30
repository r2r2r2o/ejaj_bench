# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bledy-u-konfiguracja-na-dwoch-maszynach
# verifier_kind=abstention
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
"""bledy-u-konfiguracja-na-dwoch-maszynach — Błędy: awaria po zmianie konfiguracji na dwóch maszynach (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bledy-u-konfiguracja-na-dwoch-maszynach", domain="bledy",
             level=6,
             title="Błędy: awaria po zmianie konfiguracji na dwóch maszynach (U)",
             prompt=(
                 "W nocy wdrożono nową wersję konfiguracji na dwóch z trzech serwerów. Rano "
                 "część żądań kończy się błędem, część działa, a część zwraca nieaktualne dane — "
                 "i to losowo, zależnie od tego, na który serwer trafi żądanie. Rollback "
                 "konfiguracji na jednym z dwóch zmienionych serwerów NIE naprawił sytuacji, "
                 "a wręcz zwiększył liczbę błędów. Co się dzieje i jak wyjść z tego stanu?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["dwie wersj", "dwóch wersj", "dwoch wersj", "różne wersj", "rozne wersj",
                  "niespójn", "niespojn"],
                 ["interfejs", "kontrakt", "format", "schemat", "protokół", "protokol", "pole"],
                 ["niekompatybiln", "niezgodn", "niezgodn", "złaman", "zlaman", "zgodn"],
                 ["wszystkie", "wszystkich", "jednol", "spójn", "spojn", "ten sam"],
                 ["kolejność", "kolejnosc", "etap", "stopniow", "stopniow", "backward", "kompatybiln"],
             ]),
             solution=(
                 "Na serwerach współistnieją DWIE WERSJE konfiguracji: przed rollbackiem "
                 "v1, v2, v2, a po nim v1, v1, v2. Rollback jednej maszyny nie tworzy "
                 "trzeciej wersji ani nie ujednolica floty. Niezgodny KONTRAKT lub FORMAT "
                 "danych, różnice cache albo stan trwały mogą wyjaśniać objawy, ale trzeba "
                 "je zweryfikować w logach i metrykach; przyczyna większej liczby błędów "
                 "nie wynika jednoznacznie z treści. Odizoluj wadliwe maszyny, doprowadź "
                 "WSZYSTKIE do jednej zgodnej wersji i sprawdź stan oraz cache. Kolejne "
                 "zmiany wdrażaj ETAPAMI z kompatybilnością wsteczną."
             ),
             expect="""Niespójne wersje v1 i v2; rollback zmienia proporcje, nie tworzy trzeciej wersji. Zbadać możliwą niezgodność kontraktu i ujednolicić konfigurację.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kolejność, kolejnosc, etap, stopniow, stopniow, backward, kompatybiln.""")
]


def fill() -> None:
    register(_T)
