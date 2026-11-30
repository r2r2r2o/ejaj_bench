# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=soap-h-wersja-kontraktu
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
"""soap-h-wersja-kontraktu — SOAP: po aktualizacji opisu usługi klient przestał się kompilować

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="soap-h-wersja-kontraktu", domain="soap", level=4,
             tags=["edge", "statyczna"],
             title="SOAP: po aktualizacji opisu usługi klient przestał się kompilować",
             prompt=(
                 "Dostawca opublikował nową wersję definicji usługi; po ponownym utworzeniu kodu "
                 "klienta projekt przestał się kompilować w miejscach, gdzie używał starych nazw. "
                 "Wyjaśnij, jak traktować taką definicję i jak ograniczyć skutki zmian."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["kontrakt", "opis", "wsdl", "schemat", "interfejs", "umow", "publiczn"],
                 ["generowan", "wygener", "narzędzi", "klas", "szkielet"],
                 ["niekompatybiln", "zerwanie", "wstecz", "zgodnośc", "zgodnosc"],
                 ["warstw", "oddziel", "adapter", "mapowan", "izolacj"],
             ]),
             solution=(
                 "OPIS usługi (kontrakt) jest publiczną UMOWĄ i jego zmiany są zmianami "
                 "INTERFEJSU. Wygenerowane klasy są tylko NARZĘDZIEM — regeneracja po zmianie "
                 "przynosi nowe nazwy i typy, więc kod, który się do nich odwoływał, przestaje "
                 "się kompilować. Ograniczenie skutków: (1) traktować kontrakt jako wersjonowany "
                 "i pytać dostawcę o ZGODNOŚĆ WSTECZ; (2) nie używać wygenerowanych klas w całej "
                 "aplikacji — ODDZIELIĆ je WARSTWĄ ADAPTERA z własnym modelem i MAPOWANIEM, "
                 "wtedy zmiana kontraktu dotyka jednego miejsca; (3) generować kod z przypiętej "
                 "wersji opisu wersjonowanej w repozytorium, a nie „zawsze najnowszej”; (4) "
                 "mieć testy kontraktowe. Wniosek: generowanie oszczędza pisanie, ale nie zwalnia "
                 "z izolacji."
             ),
             expect="""Kontrakt to publiczna umowa, wygenerowane klasy tylko narzędziem; warstwa adaptera i przypięta wersja opisu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: niekompatybiln, zerwanie, wstecz, zgodnośc, zgodnosc.""")
]


def fill() -> None:
    register(_T)
