# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nuget-u-pakiet-wewnetrzny-standard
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
"""nuget-u-pakiet-wewnetrzny-standard — NuGet: każdy zespół inaczej buduje swoje biblioteki

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nuget-u-pakiet-wewnetrzny-standard", domain="nuget", level=6,
             tags=["statyczna"],
             title="NuGet: każdy zespół inaczej buduje swoje biblioteki",
             prompt=(
                 "Piętnaście zespołów publikuje biblioteki i każda ma inny układ, inną wersję "
                 "i inne metadane. Opisz standard, który to porządkuje, i koszty jego "
                 "wprowadzenia."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["szablon", "standard", "konwencj", "jednol", "baza wspólna", "baza wspolna"],
                 ["metadan", "opis", "autor", "licencj", "znacznik", "tag", "repozytori", "adres"],
                 ["schemat", "semantyczn", "numeracj", "numeracja", "kiedy podnosi"],
                 ["weryfikacj", "walidacj", "sprawdzen", "potok", "pipeline", "automat", "blokuj"],
                 ["narzut", "opór", "opor", "migracj", "szkolen", "edukacj"],
             ]),
             solution=(
                 "Standard: JEDEN SZABLON projektu biblioteki (albo wspólna BAZA importowana), "
                 "KONWENCJA nazw pakietów i wersji, wymagane METADANE (OPIS, AUTOR, LICENCJA, "
                 "ZNACZNIKI, adres REPOZYTORIUM) oraz WERYFIKACJA w POTOKU, która BLOKUJE "
                 "publikację niezgodną ze standardem — bez tego standard jest życzeniem. Wersje "
                 "według SCHEMATU semantycznego z jasną regułą, kiedy podnosić którą część. "
                 "Koszty: NARZUT wdrożenia, OPÓR zespołów („u nas działa inaczej”), MIGRACJA "
                 "istniejących pakietów, CZAS i SZKOLENIA, a także utrzymanie samego szablonu. "
                 "Dlatego warto zacząć od tego, co daje natychmiastową korzyść (metadane, "
                 "wersjonowanie), a nie od rzeczy kosmetycznych; i mierzyć zgodność, żeby "
                 "wiedzieć, czy standard żyje. Standard ma sens tylko wtedy, gdy obniża koszt "
                 "konsumenta — inaczej jest biurokracją."
             ),
             expect="""Wspólny szablon i konwencje, wymagane metadane, weryfikacja blokująca publikację; koszty wdrożenia i opór.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: schemat, semantyczn, numeracj, numeracja, kiedy podnosi.""")
]


def fill() -> None:
    register(_T)
