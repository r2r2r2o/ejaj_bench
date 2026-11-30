# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=grpc-v-metadane-sekret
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
"""grpc-v-metadane-sekret — gRPC: token uwierzytelniający wędruje w złym miejscu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="grpc-v-metadane-sekret", domain="grpc", level=5,
             tags=["statyczna"],
             title="gRPC: token uwierzytelniający wędruje w złym miejscu",
             prompt=(
                 "Aplikacja przekazuje token w metadanych wywołania i token trafia do logów "
                 "oraz do usług, które nie powinny go widzieć. Wyjaśnij, jak rozdzielić "
                 "metadane i jak przekazywać poświadczenia."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["nagłów", "naglow", "header", "klucz", "prefiks", "binarn"],
                 ["poświadczen", "poswiadczen", "credential", "token", "uwierzytelnien", "uwierzytelnien"],
                 ["kanał", "channel", "połączen", "polaczen", "interceptor", "przechwyt", "warstw"],
                 ["log", "maska", "maskuj", "redakcj", "nie loguj", "wrażliw", "wrazliw"],
                 ["wyga", "krótkotrwał", "krotkotrwal", "odśwież", "odswiez", "rotacj", "zakres"],
             ]),
             solution=(
                 "Metadane mają dwie przestrzenie: zwykłe NAGŁÓWKI (widoczne, tekstowe) i "
                 "klucze BINARNE (z przyrostkiem -bin). Poświadczenia nie są danymi aplikacji, "
                 "więc nie wolno ich mieszać z metadanymi biznesowymi, które usługa przekazuje "
                 "dalej. Praktyka: (1) przekazywać token przez WARSTWĘ przechwytującą na "
                 "poziomie KANAŁU, a nie ręcznie w każdym wywołaniu; (2) w logach MASKA/"
                 "REDAKCJA nagłówków uwierzytelniających, bo inaczej sekret wycieka do "
                 "systemu logów; (3) tokeny krótkotrwałe z ODNOWIENIEM, a nie jeden długi; "
                 "(4) przy przekazywaniu dalej używać poświadczeń o ZAWĘŻONYM ZAKRESIE, żeby "
                 "usługa pośrednia nie mogła działać w imieniu użytkownika szerzej, niż musi."
             ),
             expect="""Osobne metadane binarnych poświadczeń, przechwytywacz na kanale, maskowanie w logach, krótkie tokeny.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wyga, krótkotrwał, krotkotrwal, odśwież, odswiez, rotacj, zakres.""")
]


def fill() -> None:
    register(_T)
