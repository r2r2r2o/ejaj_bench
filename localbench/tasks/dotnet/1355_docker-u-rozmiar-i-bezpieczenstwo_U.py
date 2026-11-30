# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=docker-u-rozmiar-i-bezpieczenstwo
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
"""docker-u-rozmiar-i-bezpieczenstwo — Docker: obraz produkcyjny 30 MB i nie-root (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-u-rozmiar-i-bezpieczenstwo", domain="docker", level=6, tags=["statyczna"],
             title="Docker: obraz produkcyjny 30 MB i nie-root (ultra hard)",
             prompt=(
                 "Zbuduj strategię obrazu produkcyjnego: minimalny rozmiar, brak roota, powtarzalne "
                 "buildy. Opisz etapy i pułapki."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["multistage", "wieloetapow", "wieloetap", "kilka etap"],
                 ["slim", "alpine", "distroless", "scratch", "minimalny obraz"],
                 ["non-root", "nie-root", "useradd", "uid", "numeryczn", "user "],
                 ["pin", "przypięt", "przypiet", "digest", "@sha256", "konkretna wersj", "konkretnej wersj"],
                 ["cache", "builkit", "buildkit", "warstw", "kesz"],
                 ["pułapk", "pulapk", "musl", "glibc", "brak powłoki", "shell", "cve", "aktualizacj"],
             ]),
             solution=(
                 "Strategia: MULTISTAGE — etap budowania z kompilatorem i zależnościami, a do "
                 "finalnego obrazu kopiujemy tylko artefakt (`COPY --from=build`). Bazę wybieramy "
                 "minimalną (SLIM/ALPINE/DISTROLESS/SCRATCH), co mocno zmniejsza ataki powierzchni. "
                 "Uruchamiamy jako NON-ROOT z numerycznym UID (distroless nie ma `/etc/passwd`). "
                 "Wersje PINujemy do konkretnego tagu lub DIGEST `@sha256`, żeby build był "
                 "powtarzalny. Wykorzystujemy CACHE warstw (BuildKit, kolejność od najrzadziej "
                 "zmienianych). Pułapki: ALPINE używa MUSL zamiast GLIBC (inne binarki), DISTROLESS "
                 "nie ma powłoki (trudny debug), a każde `apt-get upgrade` w Dockerfile psuje cache "
                 "i utrudnia aktualizacje CVE."
             ),
             expect="Multistage + slim/distroless + non-root UID + pin digest + cache; pułapki musl/brak shella.")
]


def fill() -> None:
    register(_T)
