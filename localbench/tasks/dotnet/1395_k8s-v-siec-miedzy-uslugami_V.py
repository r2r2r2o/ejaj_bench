# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=k8s-v-siec-miedzy-uslugami
# verifier_kind=consistency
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
"""k8s-v-siec-miedzy-uslugami — Kubernetes: po włączeniu zasad sieci usługi przestały się widzieć

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-v-siec-miedzy-uslugami", domain="kubernetes", level=5,
             tags=["statyczna"],
             title="Kubernetes: po włączeniu zasad sieci usługi przestały się widzieć",
             prompt=(
                 "Po wdrożeniu zasad ruchu sieciowego część usług przestała się nawzajem "
                 "osiągać, a inne działają. Wyjaśnij model tych zasad i jak je wdrażać bez "
                 "zrywania komunikacji."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["domyśln", "domysln", "wszystko dozwolon", "wszystko dozwolon", "brak zasad", "otwart"],
                 ["odmow", "blokuj", "deny", "zezwolen", "allow", "wymienion", "jawnie"],
                 ["wybór", "wybor", "etykiet", "label", "kierunek", "ruch przychodz", "wychodz", "wychodz"],
                 ["obserwacj", "audyt", "tryb", "log", "najpierw", "etap", "stopniow", "stopniow"],
             ]),
             solution=("Bez wybierającej polityki Pod jest domyślnie nieizolowany. NetworkPolicy "
                       "wybiera Pody etykietami i izoluje oddzielnie kierunek ingress lub egress; "
                       "zezwolenia z kilku polityk się sumują. Zezwól na wymagane połączenia po obu "
                       "stronach, w tym DNS. Odpowiedzi na dozwolone połączenia są dozwolone automatycznie, "
                       "a standardowa NetworkPolicy dopuszcza ruch między Podem i jego węzłem, więc "
                       "sondy lokalnego kubeleta nie wymagają osobnej reguły. Rozszerzenia CNI mogą "
                       "działać inaczej. Najpierw obserwacja przepływów, potem zmiany etapami."),
             expect="""Izolacja kierunkowa i suma zezwoleń; DNS i inicjowanie połączeń, odpowiedzi i ruch własnego węzła mają wyjątki; wdrażać etapami.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: domyśln, domysln, wszystko dozwolon, wszystko dozwolon, brak zasad, otwart, wybór, wybor, etykiet, label, kierunek, ruch przychodz, wychodz, wychodz.""")
]


def fill() -> None:
    register(_T)
