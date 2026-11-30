# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-v-blad-tylko-na-produkcji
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
"""debug-v-blad-tylko-na-produkcji — Debug: działa lokalnie, pada na produkcji (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="debug-v-blad-tylko-na-produkcji", domain="debug", level=5, tags=["statyczna"],
             title="Debug: działa lokalnie, pada na produkcji (very hard)",
             prompt=(
                 "Testy przechodzą, lokalnie działa, na produkcji błąd. Jakie klasy przyczyn "
                 "sprawdzać w jakiej kolejności?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["środowisk", "srodowisk", "konfiguracj", "env", "zmienne środowiskowe", "zmienne srodowiskowe"],
                 ["wersj", "version", "bibliotek", "zależnoś", "zaleznos", "lock"],
                 ["danych", "dane", "rozmiar", "wolumen", "skala", "inny zestaw"],
                 ["czas", "timezone", "strefa", "locale", "strefy czasowe", "utc"],
                 ["uprawnie", "uprawnienia", "dostęp", "dostep", "sieć", "siec", "firewall"],
                 ["log", "monitoring", "metryk", "sledz", "śledz", "reprodukcj"],
             ]),
             solution=(
                 "Kolejność: 1) ŚRODOWISKO — inne zmienne i konfiguracja; 2) WERSJE zależności "
                 "(lock/build pinowany inaczej); 3) DANE — inny rozmiar i SKALA (to, co przechodzi "
                 "na 10 rekordach, pada na milionie); 4) CZAS i LOCALE — strefa czasowa, UTC vs "
                 "lokalny, format liczb; 5) UPRAWNIENIA i SIEĆ — firewall, uprawnienia do plików. "
                 "Bez LOGÓW i METRYK z produkcji nie da się tego ustalić, więc najpierw trzeba "
                 "zapewnić obserwowalność i REPRODUKCJĘ na kopii danych."
             ),
             expect="Środowisko → wersje → dane/skala → czas/locale → uprawnienia/sieć; potrzebne logi.")
]


def fill() -> None:
    register(_T)
