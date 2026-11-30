# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=k8s-u-wielosrodowiskowa-konfiguracja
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
"""k8s-u-wielosrodowiskowa-konfiguracja — Kubernetes: opisy zasobów rozjechały się między środowiskami

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-u-wielosrodowiskowa-konfiguracja", domain="kubernetes", level=6,
             tags=["statyczna"],
             title="Kubernetes: opisy zasobów rozjechały się między środowiskami",
             prompt=(
                 "Opisy zasobów dla trzech środowisk rozjechały się: każde ma własne kopie i "
                 "nikt nie wie, które są aktualne. Zaproponuj strukturę zarządzania nimi i "
                 "wskaż, co jest trudne w takim podejściu."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["szablon", "template", "helm", "kustomiz", "baz", "podstawa", "wspóln", "wspoln"],
                 ["nakładk", "nakladk", "overlay", "wartości", "wartosci", "różnic", "roznic", "per środowisk", "per srodowisk"],
                 ["wersjonowan", "repozytorium", "git", "historia", "przegląd", "przeglad", "zmian"],
                 ["sekret", "dane wrażliw", "dane wrazliw", "poza repozytorium", "osobn", "szyfrowan"],
                 ["rozjazd", "dryf", "drift", "ręczn", "reczn", "zmian poza", "uzgodnien", "rekoncyliacj", "pilnowan"],
             ]),
             solution=(
                 "Struktura: JEDNA wspólna podstawa (SZABLON albo wspólna BAZA) plus cienkie "
                 "NAKŁADKI/WARTOŚCI różniące się per środowisko — nie trzy niezależne kopie, bo "
                 "te zawsze się rozjeżdżają. Wszystko w REPOZYTORIUM z historią i PRZEGLĄDEM, "
                 "żeby każda zmiana była widoczna. SEKRETY poza repozytorium (albo szyfrowane) i "
                 "wstrzykiwane w czasie wdrożenia. Trudne rzeczy: (1) RĘCZNE zmiany na klastrze "
                 "tworzą DRIFT, którego repozytorium nie widzi — potrzebne narzędzie pilnujące "
                 "zgodności (rekoncyliacja) i zakaz ręcznych zmian; (2) wartości per środowisko "
                 "kuszą, by dopisywać wyjątki, aż nakładki przestają być cienkie; (3) wersje "
                 "obrazów i zależności między zasobami wymagają jednolitego sposobu wydawania; "
                 "(4) ktoś musi odpowiadać za sprzątanie — bez tego powstają zasoby-sieroty."
             ),
             expect="Wspólna baza i cienkie nakładki, repozytorium z historią, sekrety poza; problemem drift i ręczne zmiany.")
]


def fill() -> None:
    register(_T)
