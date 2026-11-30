# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wcf-v-binding-dobor
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""wcf-v-binding-dobor — WCF: usługa dostępna tylko z sieci wewnętrznej, a klient jest poza nią

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wcf-v-binding-dobor", domain="wcf", level=5,
             tags=["statyczna"],
             title="WCF: usługa dostępna tylko z sieci wewnętrznej, a klient jest poza nią",
             prompt=(
                 "Ta sama usługa działa dla aplikacji w obrębie firmy, a z zewnątrz nie można jej "
                 "osiągnąć. Wyjaśnij, co decyduje o tym zasięgu, i jak to naprawić bez "
                 "pogorszenia ochrony."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["transport", "binding", "protokół", "protokol", "kanał", "kanal", "http", "tcp"],
                 ["siec", "sieci", "port", "zapor", "firewall", "adres", "dostęp", "dostep"],
                 ["bezpieczenstw", "szyfrowan", "szyfruj", "uwierzytelnien", "certyfikat", "tls"],
                 ["proxy", "brama", "bram", "pośrednik", "posrednik", "most", "ekspozycj"],
             ]),
             solution=(
                 "O zasięgu decyduje KANAŁ i wdrożenie razem: BINDING wybiera TRANSPORT "
                 "(PROTOKÓŁ, HTTP, TCP), a SIEC (ZAPORA/firewall, PORT, ADRES, DOSTĘP) decyduje, "
                 "skąd ten transport jest osiągalny. Kwalifikacja: TCP jest routowalny — "
                 "„intranet-only” to KONFIGURACJA sieci, nie cecha protokołu; nie wolno mylić "
                 "TCP z potokiem nazwanym (ten naprawdę nie wychodzi z maszyny). Jeśli wewnątrz "
                 "działa, a z zewnątrz nie, to zwykle zaporze/ADRESOWI nie ma czego przekazać "
                 "albo brak autoryzowanej ścieżki. Naprawa bez osłabiania zabezpieczeń: "
                 "autoryzowany przegląd, na zewnątrz wspierany PROTOKÓŁ za zgodą właściciela "
                 "sieci (HTTP/HTTPS z TLS i UWIERZYTELNieniem — CERTYFIKAT klienta albo token), "
                 "klient zgodny z nowym KANAŁEM, ewentualnie za PROXY/BRAMĄ (POŚREDNIK), która "
                 "kończy połączenie i przekazuje dalej — a nie otwierać wewnętrznego PORTU "
                 "na świat. Trzeba też przemyśleć model uwierzytelnienia: to, co wystarczało "
                 "wewnątrz, na zewnątrz wymaga silniejszego. Wniosek: wybór KANAŁU to decyzja "
                 "o ZASIĘGU i SZYFROWANIU jednocześnie, a nie tylko o wydajności; EKSPOZYCJA "
                 "zawsze za zgodą, nie przez obejście."
             ),
             expect="""Binding decyduje o transporcie i zasięgu; na zewnątrz HTTP/HTTPS z TLS, uwierzytelnienie i brama.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: siec, sieci, port, zapor, firewall, adres, dostęp, dostep.""")
]


def fill() -> None:
    register(_T)
