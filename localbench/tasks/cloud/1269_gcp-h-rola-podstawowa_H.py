# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gcp-h-rola-podstawowa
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
"""gcp-h-rola-podstawowa — GCP: „tylko edytor”, a konto może wszystko (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-h-rola-podstawowa", domain="gcp",
             level=4, tags=["edge", "statyczna"],
             title="GCP: „tylko edytor”, a konto może wszystko (H)",
             prompt=(
                 "Administrator nadał kontu usługowemu rolę Edytor (Editor), żeby „nie dać mu za "
                 "dużo”. Po audycie wyszło, że konto może też zmieniać uprawnienia innym i "
                 "przeglądać dane, do których nie powinno mieć dostępu. Administrator twierdzi, "
                 "że Edytor nie jest rolą właściciela, więc wszystko jest w porządku. Oceń."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["podstawow", "basic", "prymitywn", "szerok", "szerok"],
                 ["właściciel", "wlasciciel", "owner", "uprawnieniami", "uprawnien"],
                 ["iam", "polityk", "polityki", "setiampolicy", "getiampolicy"],
                 ["najmniejsz", "najmniejszych", "least privilege", "wąsk", "wask", "konkretn"],
                 ["przegląd", "przeglad", "odczyt wszystk", "odczyt wszystk", "danych"],
             ]),
             solution=(
                 "Editor to SZEROKA rola PODSTAWOWA i sama w sobie może dawać nadmierny "
                 "dostęp do zasobów i DANYCH. Nie jest to jednak WŁAŚCICIEL: rola Editor "
                 "nie przyznaje bezpośrednio `resourcemanager.projects.setIamPolicy` "
                 "do zmiany polityki IAM projektu. Zgłoszoną możliwość zmiany uprawnień "
                 "trzeba zbadać: inne role, dziedziczenie lub uprawnienia specyficzne "
                 "dla usług mogą mieć znaczenie. Przeanalizuj skuteczne uprawnienia i "
                 "logi, a następnie stosuj zasadę NAJMNIEJSZYCH uprawnień oraz WĄSKIE "
                 "role na konkretnych zasobach."
             ),
             expect="""Editor jest szeroki, ale sam nie nadaje project setIamPolicy; sprawdzić inne nadania i stosować minimalne uprawnienia.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: najmniejsz, najmniejszych, least privilege, wąsk, wask, konkretn, przegląd, przeglad, odczyt wszystk, odczyt wszystk, danych.""")
]


def fill() -> None:
    register(_T)
