# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gcp-h-konto-uslugi-klucz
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
"""gcp-h-konto-uslugi-klucz — GCP: aplikacja działa, ale nikt nie wie, czyim kosztem

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-h-konto-uslugi-klucz", domain="gcp", level=3,
             tags=["statyczna"],
             title="GCP: aplikacja działa, ale nikt nie wie, czyim kosztem",
             prompt=(
                 "Aplikacja w chmurze uwierzytelnia się materiałem pobranym ręcznie z konsoli "
                 "i wszystko działa, dopóki ktoś nie skasuje konta. Wyjaśnij, dlaczego ten "
                 "sposób jest ryzykowny i czym różni się od tożsamości nadanej samej maszynie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wyciek", "wykradzion", "leży w repo", "lezy w repo", "widoczn", "kopi"],
                 ["nie wygasa", "bezterminow", "ważny bez końca", "wazny bez konca", "dopóki nie usun", "dopoki nie usun"],
                 ["krótkotrwał", "krotkotrwal", "chwilow", "na godzin", "tymczasow"],
                 ["szerok", "całym projekcie", "calym projekcie", "wszystkie zasoby", "najmniejsz", "least privilege"],
             ]),
             solution=(
                 "TAKI MATERIAŁ to PLIK z sekretem, który leży w repozytorium lub na dysku i "
                 "NIE WYGASA sam: WYCIEK daje trwały dostęp, dopóki ktoś go ręcznie nie USUNIE. "
                 "W dodatku łatwo nadać mu ZBYT SZEROKI ZAKRES — uprawnienia w CAŁYM PROJEKCIE "
                 "zamiast NAJMNIEJSZYCH potrzebnych. Tożsamość nadana maszynie nie ma pliku: "
                 "platforma wydaje KRÓTKOTRWAŁY TOKEN z punktu metadanych, więc nie ma czego "
                 "wykraść i nic nie wymaga ręcznej obsługi."
             ),
             expect="""Ręcznie pobrany plik nie wygasa i wycieka; tożsamość maszyny daje krótkotrwały token i wąski zakres.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: szerok, całym projekcie, calym projekcie, wszystkie zasoby, najmniejsz, least privilege.""")
]


def fill() -> None:
    register(_T)
