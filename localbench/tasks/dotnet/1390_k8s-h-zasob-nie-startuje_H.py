# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=k8s-h-zasob-nie-startuje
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
"""k8s-h-zasob-nie-startuje — Kubernetes: nowy zasób wisi w oczekiwaniu bez komunikatu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-h-zasob-nie-startuje", domain="kubernetes", level=4,
             tags=["edge", "statyczna"],
             title="Kubernetes: nowy zasób wisi w oczekiwaniu bez komunikatu",
             prompt=(
                 "Po wdrożeniu nowej wersji usługi zasób pozostaje w stanie oczekiwania i nie "
                 "startuje, a w dzienniku aplikacji nie ma żadnych wpisów. Wyjaśnij, gdzie "
                 "szukać przyczyny i jakie warunki muszą być spełnione, by zasób ruszył."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["harmonogram", "scheduler", "przydzia", "przydziel", "wolny węzeł", "wolny wezel", "umieszcz"],
                 ["zdarzen", "opis zasobu", "describe", "event", "warunki gotow", "status zasobu"],
                 ["procesor", "cpu", "pamięci", "pamieci", "limit", "żądani", "zadan", "kwot"],
                 ["obraz", "image", "pobran", "rejestr", "tag", "sekret", "montowan", "montowanie"],
             ]),
             solution=(
                 "Pusta dziennik aplikacji oznacza, że proces NIGDY nie wystartował — problem "
                 "jest niżej. Trzeba czytać ZDARZENIA i OPIS zasobu (describe), bo tam widać "
                 "powód. Warunki: (1) HARMONOGRAM musi znaleźć WĘZEŁ z wolnymi zasobami — "
                 "przekroczone ŻĄDANIA procesora lub PAMIĘCI albo LIMIT KWOT trzymają zasób w "
                 "kolejce; (2) OBRAZ musi się pobrać — zły TAG, brak dostępu do REJESTRU albo "
                 "brak SEKRETU rejestru; (3) muszą rozwiązać się zależności zależne od "
                 "środowiska: montowane SEKRETY, konfiguracje, wolumeny. Częsty przypadek: "
                 "zasób czeka na wolumen, który jest przypinany do innej strefy."
             ),
             expect="""Brak startu procesu; zdarzenia pokazują brak węzła z zasobami, problem z obrazem lub wolumenem.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: harmonogram, scheduler, przydzia, przydziel, wolny węzeł, wolny wezel, umieszcz, procesor, cpu, pamięci, pamieci, limit, żądani, zadan, kwot.""")
]


def fill() -> None:
    register(_T)
