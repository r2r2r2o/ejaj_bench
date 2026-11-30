# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tool-v-kompozycja-uslug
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""tool-v-kompozycja-uslug — Narzędzia: usługi widzą się nawzajem albo nie

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.util import fold_diacritics
import re

def _compose_service_connection(text: str, reference: str = '') -> tuple[float, str]:
    import re

    body = fold_diacritics((text or '').casefold()).replace('`', '')
    shared = bool(re.search(
        r'\b(?:wspoln\w*|tej samej|ta sama|domysln\w*|default)\s+(?:\w+\s+){0,2}(?:siec\w*|network)\b', body,
    ))
    names = bool(re.search(r'\b(?:dns|nazw\w*\s+uslug\w*|alias\w*|hostname)\b', body))
    lookup = bool(re.search(r'\b(?:getent\s+ahosts|(?:getent\s+hosts|nslookup|dig|host)\s+\S+)', body)
                  or re.search(r'\b(?:zapyt\w*|sprawdz\w*|przetestuj\w*)[^.;\n]{0,75}\b(?:dns|resolver)\b', body)
                  or re.search(r'\brozwiaz\w*\s+nazw\w*[^.;\n]{0,60}\b(?:adres|ip)\b', body))
    port = bool(re.search(r'\b(?:nc|netcat|curl|telnet|wget|ss)\s+\S+', body)
                or re.search(r'\b(?:nasluch\w*|tcp|0\.0\.0\.0)\b[^.;\n]{0,65}\b(?:port\w*|aplikacj\w*|adres\w*|uslug\w*)\b', body)
                or re.search(r'\b(?:port\w*|adres\w*)[^.;\n]{0,45}\b(?:nasluch\w*|tcp)\b', body))
    publication_required = bool(re.search(
        r'\b(?:dns|nazw\w*|kontener\w*|uslug\w*)[^.!?;\n]{0,60}'
        r'(?<!nie )\b(?:trzeba|musisz|musza|wymaga\w*)\b[^.!?;\n]{0,35}'
        r'\b(?:opublikow\w*|wystaw\w*|mapow\w*|przekierow\w*)\s+port\w*', body,
    ))
    score = 0.5 * (shared and names) + 0.25 * (lookup + port)
    return (min(score, 0.5) if publication_required else score), (
        f'sieć i nazwa={shared and names} | sprawdzenie nazwy={lookup} | sprawdzenie portu={port}'
    )

_T: list[Task] = [
    Task(key="tool-v-kompozycja-uslug", domain="narzedzia", level=5,
             title="Narzędzia: usługi widzą się nawzajem albo nie",
             prompt=(
                 "W Docker Compose klient łączy się z inną usługą po jej nazwie w jednej "
                 "konfiguracji, a w drugiej połączenie nie działa. Wyjaśnij, od czego zależy "
                 "dostępność nazwy usługi z kontenera klienta. Jak sprawdzisz osobno rozwiązywanie "
                 "nazwy i połączenie z docelowym portem usługi?"
             ),
             max_tokens=1250,
             evaluator=_compose_service_connection,
             solution=(
                 "Compose domyślnie tworzy sieć projektu i rejestruje w jej DNS nazwy usług. "
                 "Własna wspólna sieć też działa, ale usługi podłączone wyłącznie do oddzielnych "
                 "sieci nie uzyskają w ten sposób dostępu po nazwie. Z kontenera klienta sprawdź "
                 "nazwę, np. `getent hosts backend`, a jeśli zwraca adres, sprawdź połączenie na "
                 "porcie kontenera, np. `nc -vz backend 8080`. Sprawdź też adres nasłuchu aplikacji: "
                 "pętla zwrotna w kontenerze nie jest osiągalna z sąsiedniego kontenera. "
                 "Publikowanie portu na hoście nie jest wymagane przy takim połączeniu."
             ),
             expect="Wspólna sieć Compose i wbudowany DNS rejestrują nazwy usług. Z kontenera klienta sprawdź osobno resolwowanie nazwy (np. getent hosts backend albo nslookup) oraz połączenie na porcie kontenera (np. nc -vz backend 8080). Sprawdź też nasłuch aplikacji na TCP (0.0.0.0) — pętla zwrotna wewnątrz kontenera jest niewidoczna dla innych; publikowanie portów na hoście nie jest potrzebne.")
]


def fill() -> None:
    register(_T)
