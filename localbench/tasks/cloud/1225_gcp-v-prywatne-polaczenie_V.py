# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gcp-v-prywatne-polaczenie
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
"""gcp-v-prywatne-polaczenie — GCP: ruch do usługi wychodzi publicznie, choć sieć ma prywatne podsieci

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-v-prywatne-polaczenie", domain="gcp", level=5,
             tags=["statyczna"],
             title="GCP: ruch do usługi wychodzi publicznie, choć sieć ma prywatne podsieci",
             prompt=(
                 "Instancje bez publicznych adresów nie mogą pobrać pakietów z internetu, a "
                 "jednocześnie mają łączyć się z usługami zewnętrznymi bez wychodzenia na świat. "
                 "Wyjaśnij oba wymagania i jak je pogodzić."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["nat", "translacj", "cloud nat", "brama", "wyjści", "wyjsci", "egress"],
                 ["prywatn", "private service", "prywatne połączen", "prywatne polaczen", "peering", "punkt końcow"],
                 ["adres", "ip", "publiczn", "bez publicznego", "nie ma publiczn"],
                 ["tras", "rout", "tabel", "domyśln", "domysln", "priorytet", "brama"],
             ]),
             solution=(
                 "Instancje bez PUBLICZNEGO ADRESU IP mogą pobierać dane z internetu "
                 "przez Cloud NAT skonfigurowany dla podsieci. TRASA do internetu ma "
                 "next hop default internet gateway; Cloud NAT nie jest next hopem trasy. "
                 "Dla obsługiwanej usługi użyj PRYWATNEGO POŁĄCZENIA, na przykład "
                 "Private Service Connect, i odpowiedniego DNS. Bardziej szczegółowa "
                 "trasa wybiera cel prywatny; dopiero przy jednakowej specyficzności "
                 "stosuje się priorytet. Sprawdź też reguły firewall."
             ),
             expect="""Cloud NAT i trasa do default internet gateway; prywatny endpoint dla usługi.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: adres, ip, publiczn, bez publicznego, nie ma publiczn.""")
]


def fill() -> None:
    register(_T)
