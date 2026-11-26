"""docker-u-aktualizacje-cve — Docker: łatanie CVE w obrazie bazowym (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-u-aktualizacje-cve", domain="docker", difficulty=5, tags=["statyczna"],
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
             expect="Świeża baza + digest + skan w CI + mniej pakietów + świadoma akceptacja ryzyka.")
]


def fill() -> None:
    register(_T)
