# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-u-wydajnosc-wzorcow
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""rx-u-wydajnosc-wzorcow — Regex: przyspieszenie walidacji w pętli

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rx-u-wydajnosc-wzorcow", domain="regex", level=6,
             title="Regex: przyspieszenie walidacji w pętli",
             prompt=(
                 "Ten sam wzorzec jest używany do sprawdzenia milionów krótkich napisów i staje się "
                 "wąskim gardłem. Opisz, gdzie traci się czas i co zmienić."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["kompilacj", "compile", "skompiluj", "raz"],
                 ["keš", "cache", "wielokrotn", "przy każdym"],
                 ["klasa", "znaków", "zakres", "zakresow"],
                 ["alternatyw", "gałęzi", "drzew", "prefiks"],
                 ["zakotwic", "od początku", "bez skanowania"],
                 ["mniej", "wcześniejsz", "odrzuc", "tanio"],
             ]),
             solution=(
                 "Pierwsza strata: wzorzec jest KOMPILOWANY od nowa PRZY KAŻDYM wywołaniu zamiast "
                 "RAZ — trzeba go SKOMPILOWAĆ na zewnątrz pętli albo trzymać w KEŠU. Druga: zbyt "
                 "ogólne KLASY ZNAKÓW i kropka; zawężenie ZAKRESÓW zmniejsza liczbę ścieżek. "
                 "Trzecia: ALTERNATYWY sprawdzane po kolei — warto uporządkować GAŁĘZIE tak, by "
                 "najczęstsza była pierwsza, albo zamienić je na klasę znaków. Czwarta: brak "
                 "ZAKOTWICZENIA każe silnikowi SKANOWAĆ każdą pozycję, a przy walidacji całości "
                 "wystarczy sprawdzić początek. Piąta, najskuteczniejsza: ODRZUCAĆ tanio i "
                 "WCZEŚNIEJ — długość, dozwolone znaki — zanim w ogóle uruchomi się wzorzec."
             ),
             expect="""Kompilacja raz, zawężone klasy, zakotwiczenie, wczesne odrzucanie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: keš, cache, wielokrotn, przy każdym, klasa, znaków, zakres, zakresow, alternatyw, gałęzi, drzew, prefiks.""")
]


def fill() -> None:
    register(_T)
