# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nuget-u-prywatny-rejestr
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
"""nuget-u-prywatny-rejestr — NuGet: własny rejestr pakietów dla wielu zespołów

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nuget-u-prywatny-rejestr", domain="nuget", level=6,
             tags=["statyczna"],
             title="NuGet: własny rejestr pakietów dla wielu zespołów",
             prompt=(
                 "Firma chce własny rejestr pakietów dla kilkunastu zespołów. Opisz wymagania, "
                 "które musi spełniać, i ryzyka eksploatacyjne takiego rozwiązania."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["uwierzytelnien", "uwierzytelnien", "tożsamośc", "tozsamosc", "sso", "integracj", "logowan"],
                 ["uprawnie", "rol", "zapis", "odczyt", "zakres", "zespół", "zespol", "separacj"],
                 ["dostępnośc", "dostepnosc", "kopi", "backup", "replik", "awari", "zapas", "szczegól"],
                 ["retencj", "przechowywan", "czyszczen", "wersj", "stare", "archiwum", "rozmiar"],
                 ["lustr", "proxy", "cache", "bufor", "zewnętrzn", "zewnetrzn", "publiczn"],
             ]),
             solution=(
                 "Wymagania: (1) UWIERZYTELNIANIE zintegrowane z firmową TOŻSAMOŚCIĄ (jedno "
                 "logowanie), (2) UPRAWNIENIA w podziale na zespół i operację — zapis tylko dla "
                 "potoku danego zespołu, nie dla wszystkich; (3) DOSTĘPNOŚĆ i KOPIE: rejestr staje "
                 "się zależnością krytyczną, bez niego nikt nie zbuduje wydania, więc potrzebne "
                 "KOPIE, ewentualnie REPLIKA i plan na AWARIĘ; (4) RETENCJA: pakiety i wersje "
                 "narastają, trzeba je ARCHIWIZOWAĆ i czyścić, bo ROZMIAR rośnie szybciej, niż "
                 "się wydaje; (5) LUSTRO pakietów zewnętrznych — przez PROXY/ BUFOR, żeby "
                 "budowanie nie zależało od dostępności publicznego kanału i dało się zablokować "
                 "niechciane wersje. Ryzyka: rejestr jako pojedynczy punkt awarii, wyciek "
                 "prywatnych pakietów przez zbyt szerokie uprawnienia odczytu, brak kontroli nad "
                 "tym, kto publikuje, i „wewnętrzna pustka” po odejściu osoby, która go "
                 "utrzymywała. Wniosek: to usługa produkcyjna, nie dodatek — wymaga właściciela i "
                 "monitoringu."
             ),
             expect="""Uwierzytelnianie i uprawnienia per zespół, kopie i dostępność, retencja, lustro kanału publicznego.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: uwierzytelnien, uwierzytelnien, tożsamośc, tozsamosc, sso, integracj, logowan.""")
]


def fill() -> None:
    register(_T)
