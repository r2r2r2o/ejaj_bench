# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=k8s-v-konfiguracja-w-obrazie
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""k8s-v-konfiguracja-w-obrazie — Kubernetes: ten sam obraz działa inaczej na dwóch środowiskach

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-v-konfiguracja-w-obrazie", domain="kubernetes", level=5,
             tags=["statyczna"],
             title="Kubernetes: ten sam obraz działa inaczej na dwóch środowiskach",
             prompt=(
                 "Ten sam pakiet aplikacji zachowuje się inaczej na dwóch instalacjach, choć "
                 "jego zawartość jest identyczna. Wyjaśnij, co jeszcze wpływa na zachowanie "
                 "procesu, i jak to uporządkować."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["konfiguracj", "zmiennych", "środowisk", "srodowisk", "env", "parametr", "ustawien"],
                 ["mapa", "mapy", "configmap", "sekret", "secret", "montowan", "wstrzykiwan", "wolumen"],
                 ["wartości domyśln", "wartosci domysln", "zaszy", "wbudowan", "ukryt", "cichy fallback", "cichym fallbackiem"],
                 ["jeden obraz", "ten sam obraz", "wszystkie środowisk", "wszystkich srodowisk", "zewnętrzn", "zewnetrzn", "rozdziel"],
             ]),
             solution=(
                 "Zachowanie procesu zależy nie tylko od OBRAZU, ale też od KONFIGURACJI "
                 "dostarczonej z zewnątrz: ZMIENNYCH środowiska, zamontowanych MAP i SEKRETÓW "
                 "oraz parametrów startowych. Trzy typowe przyczyny rozjazdu: (1) w obrazie "
                 "siedzą WARTOŚCI DOMYŚLNE, które na jednym środowisku są nadpisane, a na innym "
                 "nie — proces działa „po cichu” inaczej; (2) zmienna jest w jednym miejscu "
                 "literówką i aplikacja bierze fallback; (3) konfiguracja jest MONTOWANA jako "
                 "plik, więc zmiana w źródle nie odświeża procesu bez restartu. Porządek: "
                 "wszystkie ustawienia poza obrazem, JAWNE i wersjonowane, brak „magicznych” "
                 "domyślnych, ten sam szkielet konfiguracji na wszystkich środowiskach różniący "
                 "się tylko wartościami, a przy starcie walidacja obecności wymaganych "
                 "parametrów, żeby brak kończył się głośnym błędem, nie cichym fallbackiem."
             ),
             expect="""Konfiguracja przez zmienne, mapy i sekrety; ukryte wartości domyślne w obrazie, walidacja na starcie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: jeden obraz, ten sam obraz, wszystkie środowisk, wszystkich srodowisk, zewnętrzn, zewnetrzn, rozdziel.""")
]


def fill() -> None:
    register(_T)
