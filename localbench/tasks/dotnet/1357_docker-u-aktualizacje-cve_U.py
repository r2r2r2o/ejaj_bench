# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=docker-u-aktualizacje-cve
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
"""docker-u-aktualizacje-cve — Docker: łatanie CVE w obrazie bazowym (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-u-aktualizacje-cve", domain="docker", level=6, tags=["statyczna"],
             title="Docker: łatanie CVE w obrazie bazowym (ultra hard)",
             prompt=(
                 "Skaner zgłasza 40 podatności w obrazie, wszystkie w bibliotekach systemowych. "
                 "Zaprojektuj proces, który je ograniczy i utrzyma w czasie."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["obraz bazow", "bazow", "base image", "nadrzędn", "nadrzedn", "zaktualizuj baz"],
                 ["przebud", "rebuild", "na nowo zbudow", "harmonogram", "regularnie"],
                 ["pin", "digest", "sha256", "konkretn", "przypię", "przypie"],
                 ["ska", "trivy", "grype", "grype", "skaner", "pipeline", "ci"],
                 ["mniej pakietow", "minimaln", "slim", "distroless", "usuń niepotrzebn", "usun niepotrzebn"],
                 ["wyjątk", "wyjatk", "akceptacj", "ryzyk", "świadom", "swiadom", "udokument"],
             ]),
             solution=(
                 "Podatności są w BIBLIOTEKACH systemowych obrazu bazowego, więc nie naprawia ich "
                 "zmiana własnego kodu. Proces: regularnie PRZEBUDOWYWAĆ obraz na świeżym obrazie "
                 "BAZOWYM (harmonogram, nie „raz na rok”) i PIN-ować bazę do DIGEST, żeby wiedzieć, "
                 "co jest w środku. Skany (TRIVY/Grype) wbudowane w CI mają blokować merge przy "
                 "krytycznych CVE. Trzeci filar: MNIEJ PAKIETÓW — SLIM/distroless i usuwanie "
                 "niepotrzebnych zależności zmniejsza powierzchnię ataku. Nie da się zejść do zera: "
                 "dla pozostałych robi się świadomą AKCEPTACJĘ RYZYKA z udokumentowanym terminem."
             ),
             expect="""Świeża baza + digest + skan w CI + mniej pakietów + świadoma akceptacja ryzyka.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: obraz bazow, bazow, base image, nadrzędn, nadrzedn, zaktualizuj baz, przebud, rebuild, na nowo zbudow, harmonogram, regularnie.""")
]


def fill() -> None:
    register(_T)
