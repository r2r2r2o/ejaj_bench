# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=k8s-u-rola-i-uprawnienia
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
"""k8s-u-rola-i-uprawnienia — Kubernetes: aplikacja ma uprawnienia, które pozwalają przejąć klaster

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-u-rola-i-uprawnienia", domain="kubernetes", level=6,
             tags=["statyczna"],
             title="Kubernetes: aplikacja ma uprawnienia, które pozwalają przejąć klaster",
             prompt=(
                 "Zespół nadał aplikacji szerokie uprawnienia, żeby „działało”, a audyt wykazał, "
                 "że przejęcie tej aplikacji pozwala przejąć cały klaster. Opisz, jak do tego "
                 "dochodzi, i jak ograniczyć uprawnienia bez psucia funkcji."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["uprawnie", "rol", "binding", "rbac", "najmniejsz", "najmniejszy zakres", "least"],
                 ["token", "poświadczen", "poswiadczen", "konto usługi", "service account", "sekret"],
                 ["tworzy", "tworzen", "podstaw", "własny zasób", "wlasny zasob", "escalat", "podniesien"],
                 ["przestrzeń nazw", "przestrzen nazw", "zakres", "globaln", "klastrow", "cluster"],
                 ["audyt", "przegląd", "przeglad", "narzędzi", "narzedzi", "wykry", "regularn", "skan"],
             ]),
             solution=(
                 "Klasyczna ścieżka eskalacji: aplikacja ma prawo TWORZYĆ zasoby albo czytać "
                 "SEKRETY, a jej POŚWIADCZENIA (TOKEN konta usługi) są dostępne w jej własnym "
                 "środowisku. Kto przejmie aplikację, ten przejmuje tożsamość i może uruchomić "
                 "własny kod z tymi uprawnieniami — a jeśli są one nadane na poziomie "
                 "KLASTRA/globalnym, kontrola jest całkowita. Ograniczanie: (1) RBAC według "
                 "NAJMNIEJSZEGO zakresu, wyłącznie w jednej PRZESTRZENI NAZW, z listą "
                 "konkretnych zasobów i czasowników; (2) nie dawać praw do tworzenia zasobów i "
                 "czytania sekretów, jeśli nie są konieczne; (3) nie montować tokenu tam, gdzie "
                 "niepotrzebny; (4) rozdzielić konta usługi per aplikacja, żeby jedna dziura nie "
                 "dawała wspólnej tożsamości; (5) AUDYT regularny i SKAN, który wykrywa "
                 "niebezpieczne kombinacje praw. Uczciwie: pełne bezpieczeństwo wymaga też "
                 "kontroli nad obrazami i procesem wdrażania, bo przejęcie łańcucha dostaw daje "
                 "to samo."
             ),
             expect="""Token konta usługi i prawo tworzenia zasobów dają eskalację; RBAC w jednej przestrzeni, audyt i skan.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: przestrzeń nazw, przestrzen nazw, zakres, globaln, klastrow, cluster.""")
]


def fill() -> None:
    register(_T)
