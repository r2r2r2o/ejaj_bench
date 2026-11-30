# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gcp-h-klucz-konta-serwisowego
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
"""gcp-h-klucz-konta-serwisowego — GCP: aplikacja działa po utworzeniu klucza JSON (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-h-klucz-konta-serwisowego", domain="gcp", level=4,
             tags=["statyczna", "edge"],
             title="GCP: aplikacja działa po utworzeniu klucza JSON (H)",
             prompt=(
                 "Aplikacja na Compute Engine nie mogła się uwierzytelnić do Cloud Storage, więc "
                 "zespół utworzył klucz konta serwisowego, wgrał JSON na maszynę i wszystko "
                 "zadziałało. Wyjaśnij, co poszło nie tak pierwotnie i dlaczego to rozwiązanie "
                 "jest gorsze."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["zakres", "scope", "ograniczon", "uprawnien", "uprawnień", "rol"],
                 ["konto serwisow", "service account", "domyśln", "domysln", "przypisan", "przypisane"],
                 ["klucz", "json", "sekret", "wyciek", "wycieka", "rotacj"],
                 ["tożsamoś", "tozsamosc", "workload identity", "federacj", "federac", "metadan",
                  "token", "bezkluczow"],
                 ["co najmniej", "zasad", "najmniejszych uprawnie", "least privilege", "nadmiarow"],
             ]),
             solution=(
                 "Z samych objawów nie znamy przyczyny: sprawdź, czy maszyna ma "
                 "przypisane KONTO SERWISOWE, jego ROLE IAM na bucketcie i ZAKRES "
                 "OAuth (scope) instancji. Obie warstwy muszą pozwalać na dostęp; "
                 "dodanie roli nie poszerzy niewystarczającego scope. Napraw brakującą "
                 "tożsamość, rolę lub scope zgodnie z potrzebą, stosując zasadę "
                 "NAJMNIEJSZYCH UPRAWNIEŃ. Użyj ADC i krótkotrwałego TOKENU z METADANYCH. "
                 "KLUCZ JSON jest długotrwałym sekretem, grozi WYCIEKIEM i wymaga ROTACJI."
             ),
             expect="""Sprawdź konto, role IAM i scope VM; metadane zamiast klucza JSON.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: konto serwisow, service account, domyśln, domysln, przypisan, przypisane, co najmniej, zasad, najmniejszych uprawnie, least privilege, nadmiarow.""")
]


def fill() -> None:
    register(_T)
