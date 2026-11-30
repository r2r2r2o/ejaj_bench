# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=docker-v-user-root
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
"""docker-v-user-root — Docker: proces jako root i jego skutki (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-v-user-root", domain="docker", level=5, tags=["statyczna"],
             title="Docker: proces jako root i jego skutki (very hard)",
             prompt=(
                 "Kontener działa domyślnie jako root. Zespół dodaje `USER app` na końcu "
                 "Dockerfile'a. Aplikacja przestaje działać, bo nie może zapisać do "
                 "`/app/cache`.\n"
                 "a) Dlaczego katalog nie jest zapisywalny?\n"
                 "b) Co trzeba zmienić — w jakiej kolejności?\n"
                 "c) Czy `USER app` sam w sobie zwiększa bezpieczeństwo? Uzasadnij."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["właściciel", "wlasciciel", "owner", "chown"],
                 ["root", "uid 0", "uprawnien"],
                 ["chown", "przed", "przed user", "wcześniej", "wczesniej"],
                 ["tak", "zmniejsza", "ogranicza", "least privilege", "mniejsze szkody"],
                 ["capabilities", "cap_add", "uprawnienia jądra", "uprawnienia jadra", "root w kontenerze"],
             ]),
             solution=(
                 'a) Katalog `/app/cache` należy do roota (utworzony przez COPY/RUN jako '
                 'root), a `USER app` zmienia użytkownika procesu — app nie ma prawa zapisu.\n'
                 'b) Trzeba `chown -R app /app/cache` (albo `COPY --chown=app`) PRZED '
                 'instrukcją `USER app`, bo po przełączeniu użytkownika nie masz już praw '
                 'do zmiany właściciela.\n'
                 'c) Tak, ale nie jest to pełne bezpieczeństwo: ogranicza szkody (least '
                 'privilege) — proces bez roota nie może np. zamontować ani zmienić '
                 'plików systemowych. Nadal jednak kontener dzieli jądro z hostem, a '
                 'uprawnienia jądra (capabilities) mogą być szerokie — dlatego stosuje '
                 'się też `--cap-drop`, `read-only` i user namespaces.'
             ),
             expect="""Katalog roota; chown przed USER; USER zmniejsza szkody, ale nie izoluje od jądra.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: capabilities, cap_add, uprawnienia jądra, uprawnienia jadra, root w kontenerze.""")
]


def fill() -> None:
    register(_T)
