# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=azure-u-migracja-hybrydowa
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
"""azure-u-migracja-hybrydowa — Azure: migracja etapami, dwa światy naraz

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-u-migracja-hybrydowa", domain="azure", level=6,
             tags=["statyczna"],
             title="Azure: migracja etapami, dwa światy naraz",
             prompt=(
                 "Firma przenosi system z serwerowni do chmury etapami, przez wiele miesięcy. "
                 "Część usług zostaje lokalnie. Zaproponuj architekturę łączącą oba środowiska "
                 "i wskaż, gdzie powstają najgroźniejsze konsekwencje."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["sieć", "siec", "vpn", "expressroute", "połączen", "polaczen", "tunel"],
                 ["tożsamośc", "tozsamosc", "identity", "katalog", "synchronizacj", "jednokrotn"],
                 ["opóźnien", "opoznien", "latencj", "przepustowoś", "przepustowosc", "pasmo"],
                 ["dane", "baza", "replikacj", "spójn", "spojn", "dwukierunk"],
                 ["nazw", "dns", "rozstrzyg", "adres", "trasowan", "rout"],
             ]),
             solution=(
                 "Szkielet: SIEĆ łącząca oba środowiska (VPN albo dzierżawione łącze ExpressRoute) "
                 "plus WSPÓLNA TOŻSAMOŚĆ (katalog synchronizowany, jednokrotne logowanie), żeby "
                 "użytkownik i uprawnienia nie dublowały się w dwóch światach. Najgroźniejsze "
                 "konsekwencje są trzy. (1) OPÓŹNIENIE I PRZEPUSTOWOŚĆ: to, co lokalnie było "
                 "wywołaniem w pamięci, staje się żądaniem przez sieć — trzeba przeliczyć budżet "
                 "czasowy i rozmiary transferu. (2) DANE: dwie bazy po dwóch stronach wymagają "
                 "decyzji o kierunku REPLIKACJI i akceptacji SPÓJNOŚCI opóźnionej; zapis w obie "
                 "strony bez planu konfliktów kończy się rozjazdem. (3) NAZWY I TRASOWANIE: "
                 "rozstrzyganie nazw musi wiedzieć, gdzie zasób mieszka, inaczej ruch chodzi "
                 "okrężnie albo wcale. Dodatkowo: ruch międzysystemowy bywa płatny i to on "
                 "zaskakuje w rachunku."
             ),
             expect="Sieć + wspólna tożsamość; opóźnienia zamiast wywołań lokalnych, kierunek replikacji, DNS.")
]


def fill() -> None:
    register(_T)
