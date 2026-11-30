# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=docker-u-multiarch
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
"""docker-u-multiarch — Docker: obraz multi-arch i emulacja (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-u-multiarch", domain="docker", level=6, tags=["statyczna"],
             title="Docker: obraz multi-arch i emulacja (ultra hard)",
             prompt=(
                 "Obraz zbudowany na Macu M3 (arm64) działa lokalnie, ale na serwerze "
                 "x86_64 kończy się `exec format error`. Zespół dodaje `--platform=linux/amd64` "
                 "przy budowaniu i obraz działa, ale jest 3× wolniejszy.\n"
                 "a) Skąd `exec format error`?\n"
                 "b) Dlaczego obraz z `--platform` jest wolny na serwerze?\n"
                 "c) Jak zbudować obraz natywny dla obu architektur?\n"
                 "d) Jak sprawdzić architekturę obrazu bez uruchamiania?"
             ),
             max_tokens=1300,
             evaluator=must_have([
                 ["architektur", "arch", "arm64", "aarch64", "x86"],
                 ["emulacj", "qemu", "binfmt", "tłumacz", "tlumacz"],
                 ["buildx", "manifest", "multi-arch", "multiarch"],
                 ["buildx build", "manifest list", "manifest", "osobny build", "dla każdej architektur"],
                 ["inspect", "manifest inspect", "docker inspect", "skopeo"],
                 ["format", "elf", "binar", "nie pasuje", "zły format", "zly format"],
             ]),
             solution=(
                 'a) `exec format error` = binarny format pliku (ELF) nie pasuje do '
                 'architektury jądra — obraz arm64 na maszynie x86_64.\n'
                 'b) Bo `--platform=linux/amd64` na Macu M3 buduje przez EMULACJĘ (QEMU/'
                 'binfmt) — tak zbudowany obraz zawiera binaria amd64, ale zbudowane '
                 'wolniej i czasem z innym runtime; wolne jest budowanie, a nie '
                 'uruchomienie… chyba że obraz odpala emulację także w runtime.\n'
                 'c) `docker buildx build --platform linux/amd64,linux/arm64 -t ... --push` '
                 '— powstaje manifest list (multi-arch), a klient pobiera właściwą wersję.\n'
                 'd) `docker manifest inspect obraz | grep architecture` albo '
                 '`docker image inspect --format "{{.Architecture}}"`, albo `skopeo inspect`.'
             ),
             expect="""Różna architektura binariów; buildx multi-arch z manifest list; inspect/skopeo.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: emulacj, qemu, binfmt, tłumacz, tlumacz.""")
]


def fill() -> None:
    register(_T)
