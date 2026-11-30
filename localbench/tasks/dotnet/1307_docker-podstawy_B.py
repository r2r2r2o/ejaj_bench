# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=docker-podstawy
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
"""docker-podstawy — Docker: obraz vs kontener, warstwy (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-podstawy", domain="docker", kind="text", level=1,
             tags=["statyczna"],
             title="Docker: obraz vs kontener, warstwy (banalne)",
             prompt=("Czym różni się obraz od kontenera? Co to są warstwy i dlaczego kolejność "
                     "instrukcji w Dockerfile ma znaczenie dla cache?"),
             max_tokens=900,
             evaluator=must_have([
                 ['niezmienny', 'read-only', 'szablon', 'nie ulega zmianie'],
                 ['warstwa zapisywalna', 'zapisywaln', 'warstwa do zapisu', 'zmiany znikaja'],
                 ['przebudow', 'unieważnia', 'uniewaznia', 'wszystkie późniejsze'],
                 ['kolejność', 'kolejnosc', 'od najrzadziej', 'najpierw zależności'],
             ]),
             expect="Obraz to niezmienny szablon (read-only warstwy), kontener to uruchomiona "
                    "instancja z dodatkową warstwą zapisywalną. Warstwa systemu plików to osobny zapis "
                    "w obrazie; nie każda instrukcja musi taką warstwę tworzyć (np. metadane/konfiguracja/cache). "
                    "Zmiana wcześniejszej cache-istotnej instrukcji unieważnia cache wszystkich kolejnych — "
                    "dlatego kolejność ma znaczenie: najpierw zależności, potem kod.",
             solution='Obraz = niezmienny szablon z warstw read-only; kontener = uruchomiony obraz + warstwa zapisywalna, w której zmiany znikają po usunięciu kontenera. W klasycznych storage drivers operacje dodające zawartość, np. COPY/RUN, tworzą warstwy systemu plików; niektóre instrukcje, np. LABEL lub CMD, służą głównie do metadanych/konfiguracji i nie muszą tworzyć takiej warstwy (dokładny model zależy od buildera/storage driver). Zmiana wcześniejszej cache-istotnej instrukcji unieważnia kolejne, więc kolejność ma znaczenie: najpierw zależności, potem kod, żeby cache działał.')
]


def fill() -> None:
    register(_T)
