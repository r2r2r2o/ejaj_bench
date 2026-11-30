# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=grpc-h-deadline-rozpycha-sie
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
"""grpc-h-deadline-rozpycha-sie — gRPC: termin przekraczany mimo szybkiego serwera (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="grpc-h-deadline-rozpycha-sie", domain="grpc", level=4,
             tags=["statyczna", "edge"],
             title="gRPC: termin przekraczany mimo szybkiego serwera (H)",
             prompt=(
                 "Klient ustawia deadline 2 s na wywołanie, a serwer odpowiada w 50 ms. Mimo to "
                 "część wywołań kończy się błędem DEADLINE_EXCEEDED. Wyjaśnij możliwe przyczyny "
                 "i jak je rozdzielić."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["deadline", "termin", "propagowan", "propaguje", "przekazywan", "przekazywany",
                  "dziedzicz"],
                 ["kolejk", "kolejce", "zator", "przeciążen", "przeciazen", "wąskim gardle",
                  "waskim gardle", "pula", "limit"],
                 ["retry", "ponowien", "ponowne", "backoff", "próby", "proby"],
                 ["połączen", "polaczen", "handshake", "tls", "dns", "sieci", "proxy", "balanser"],
                 ["zużyty", "zuzyty", "zmierz", "pomiar", "metryk", "śledzen", "sledzen", "trace", "log"],
             ]),
             solution=(
                 "DEADLINE_EXCEEDED nie znaczy „serwer liczył za długo” — znaczy „po stronie "
                 "klienta minął TERMIN”. Termin jest PROPAGOWANY w nagłówku `grpc-timeout`, więc "
                 "liczy się CAŁY czas: DNS, TLS HANDSHAKE, PRÓBY PONOWIENIA (RETRY z BACKOFF), "
                 "kolejka w PULI połączeń i dopiero na końcu praca serwera. Najczęstsze przyczyny: "
                 "(1) wyczerpana PULA połączeń i ŻĄDANIA CZEKAJĄ w KOLEJCE, (2) PRZEŁADOWANIE — "
                 "serwer szybki dla jednego żądania, ale zator przy wielu, (3) RETRY mnożą ruch i "
                 "POGARSZAJĄ zator (retry storm), (4) sieć i PROXY. Rozdzielenie wymaga POMIARU po "
                 "stronach: metryki i śledzenie pokazują, ile czasu zjadła kolejka, ile sieć, a "
                 "ile serwer — bez tego „szybki serwer” jest tylko założeniem. Praktyka: deadline "
                 "na najdłuższym dopuszczalnym czasie CAŁEGO łańcucha, budżet czasu na każdy etap, "
                 "retry z limitem i backoffem, alert na odrzucenia z kolejki."
             ),
             expect="""Deadline obejmuje całą ścieżkę klienta (kolejka, retry, sieć), nie tylko pracę serwera; potrzebne metryki/trace, limity retry, budżet czasu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: połączen, polaczen, handshake, tls, dns, sieci, proxy, balanser.""")
]


def fill() -> None:
    register(_T)
