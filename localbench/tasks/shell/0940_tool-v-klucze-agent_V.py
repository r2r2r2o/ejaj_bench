# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tool-v-klucze-agent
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
"""tool-v-klucze-agent — Narzędzia: klucz działa raz, potem przestaje

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="tool-v-klucze-agent", domain="narzedzia", level=5,
             title="Narzędzia: klucz działa raz, potem przestaje",
             prompt=(
                 "Połączenie bez hasła działa przez chwilę, a potem wraca do pytania o hasło. "
                 "Opisz przyczyny i sposób diagnozy."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["agent", "keys", "ssh-add"],
                 ["przekazywan", "forward", "agent-forwarding"],
                 ["sesj", "wylogowan", "środowisk", "zmienna"],
                 ["uprawnieni", "chmod", "właściciel"],
                 ["-vvv", "verbose", "log"],
                 ["plik", "config", "identityfile", "which"],
             ]),
             solution=(
                 "Najczęściej to AGENT: klucz został dodany do agenta, który żyje tylko w obrębie "
                 "jednej SESJI — po wylogowaniu lub w nowym oknie agent jest inny i klucza nie ma. "
                 "Drugi wariant to PRZEKAZYWANIE agenta: działa tylko przy połączeniach z włączoną "
                 "opcją, a przy łańcuchu skoków po drodze gubi się. Trzeci: środowisko wskazuje "
                 "inny plik klucza, niż myślisz (zmienna wskaże plik, który nie istnieje). Czwarty: "
                 "UPRAWNIENIA pliku zmienione przez kopiowanie. Diagnoza: tryb `-vvv`, sprawdzenie "
                 "listy kluczy w agencie oraz tego, który plik jest faktycznie brany pod uwagę."
             ),
             expect="""Agent per sesja, forward, zmienne środowiska, uprawnienia; -vvv.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: plik, config, identityfile, which.""")
]


def fill() -> None:
    register(_T)
