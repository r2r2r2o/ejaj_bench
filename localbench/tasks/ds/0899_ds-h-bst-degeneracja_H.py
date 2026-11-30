# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-h-bst-degeneracja
# verifier_kind=consistency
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
"""ds-h-bst-degeneracja — Struktury: drzewo wyszukiwania zwalnia po danych z licznika

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ds-h-bst-degeneracja", domain="struktury_danych", level=4,
             tags=["edge", "statyczna"],
             title="Struktury: drzewo wyszukiwania zwalnia po danych z licznika",
             prompt=(
                 "Na danych przypadkowych operacje są szybkie, a na numerach nadawanych po "
                 "kolei coraz wolniejsze — aż do poziomu ciągłego przeglądania. Wyjaśnij, "
                 "dlaczego struktura traci zalety przy takim porządku danych, i jak temu "
                 "zapobiec."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["niezrównoważon", "niezrownowazon", "zrównoważon", "zrownowazon", "balans", "wysokośc", "wysokosc", "głębokośc", "glebokosc"],
                 ["rosnąc", "rosnac", "uporządkowan", "posortowan", "kolejnośc", "kolejnosc", "z lewej"],
                 ["lista", "lista wiązan", "liniow", "łańcuch", "lancuch", "ogon", "przeglądan", "przegladan"],
                 ["rotacj", "wyważ", "wywaz", "samobalansuj", "losow", "przestaw", "kolejność wstawiania", "kolejnosc wstawiania"],
             ]),
             solution=(
                 "Drzewo wyszukiwania bez reguły BALANSU przy WSTAWIANIU danych już "
                 "UPORZĄDKOWANYCH (rosnących) tworzy NIEWYRÓWNOWAŻONą strukturę o WYSOKOŚCI "
                 "równej liczbie elementów — w praktyce LISTĘ (ŁAŃUCH) z dziećmi po jednej "
                 "stronie, więc koszt staje się LINIOWY. Dla danych losowych GŁĘBOKOŚĆ rośnie "
                 "logarytmicznie, stąd różnica. Zaradzić można przez ROTACJE i samobalansowanie "
                 "(drzewo AVL, czerwono-czarne), LOSOWANIE KOLEJNOŚCI WSTAWIANIA albo zamianę na "
                 "drzewo zbalansowane wbudowane w bibliotekę. Kopiec pomaga w dostępie do ekstremum, "
                 "ale zwykły kopiec nie zapewnia logarytmicznego wyszukiwania dowolnego klucza. "
                 "Praktyka: jeśli dane pochodzą z licznika identyfikatorów, uporządkowanie jest "
                 "regułą, nie wyjątkiem — struktura musi mieć WYWAŻANIE albo losową kolejność."
             ),
             expect="""Uporządkowane wstawianie degeneruje drzewo do listy; rotacje/balansowanie albo losowa kolejność.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: lista, lista wiązan, liniow, łańcuch, lancuch, ogon, przeglądan, przegladan.""")
]


def fill() -> None:
    register(_T)
