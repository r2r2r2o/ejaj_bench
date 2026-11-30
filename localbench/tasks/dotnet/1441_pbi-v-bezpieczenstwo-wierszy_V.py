# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pbi-v-bezpieczenstwo-wierszy
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""pbi-v-bezpieczenstwo-wierszy — Power BI: użytkownik widzi dane, których nie powinien

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="pbi-v-bezpieczenstwo-wierszy", domain="powerbi", level=5,
             tags=["statyczna"],
             title="Power BI: użytkownik widzi dane, których nie powinien",
             prompt=(
                 "Ten sam model obsługuje wielu klientów, a filtry mają ograniczać dane do "
                 "własnych. Opisz, jak zorganizować taki dostęp i gdzie takie zabezpieczenie "
                 "zawodzi."
             ),
             max_tokens=650,
             # F0521: RLS o najmniejszych uprawnieniach dla konsumentów-Viewer;
             # reguły tam, gdzie potrzebne (propagacja przez relacje); role
             # statyczne i dynamiczne to osobne wybory.
             evaluator=reject_specific_claim(must_have([
                 ["rol", "rls", "reguł", "regul", "ograniczen", "poziom wiersz", "poziomu wiersz"],
                 ["viewer", "konsument", "najmniejszych uprawnień", "najmniejsze uprawnienia",
                  "least privilege", "tożsamośc", "tozsamosc", "użytkownik", "uzytkownik"],
                 ["propagacj", "ścieżk", "sciezk", "relacj", "mapowan", "słownik", "slownik",
                  "statyczn", "dynamiczn"],
                 ["weryfikacj", "testować z konta", "testowac z konta", "konto docelowe",
                  "konto użytkownika", "konto uzytkownika", "obejśc", "obejsc", "przypadek graniczn"],
             ]), ["każda tabela musi mieć", "kazda tabela musi miec", "wszystkie tabele muszą",
                   "wszystkie tabele musza", "reguły muszą pokrywać wszystkie",
                   "reguly musza pokrywac wszystkie", "mapowanie jest obowiązkowe",
                   "mapowanie jest obowiazkowe"]),
             solution=(
                 "Dostęp ogranicza się przez ROLE (RLS) z REGUŁAMI na poziomie WIERSZY dla "
                 "konsumentów z rolą VIEWER — zasada najmniejszych uprawnień. Reguły definiuje "
                 "się tam, gdzie są potrzebne, a dostęp płynie przez PROPAGACJĘ w modelu "
                 "(relacje i ustawienia zabezpieczeń) — nie każda tabela potrzebuje własnej "
                 "reguły. Role STATYCZNE (stały zestaw) i DYNAMICZNE (filtr z tożsamości "
                 "użytkownika, z TABELĄ MAPOWANIA/SŁOWNIKIEM) to osobne wybory. Zawodzą: "
                 "testy z konta administratora (widzi wszystko), OBEJŚCIA przez kierunek "
                 "relacji, eksporty i buforowanie — każde z własnymi regułami dziedziczenia "
                 "uprawnień. Dlatego każdą rolę trzeba WERYFIKOWAĆ z konta docelowego "
                 "użytkownika, sprawdzać ŚCIEŻKI filtra i przypadek GRANICZNY."
             ),
             expect="""Role na poziomie wierszy z tożsamości; wszystkie tabele pokryte, mapowanie w słowniku, testować kontem użytkownika.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: weryfikacj, testować z konta, testowac z konta, konto docelowe, konto użytkownika, konto uzytkownika, obejśc, obejsc, przypadek graniczn.""")
]


def fill() -> None:
    register(_T)
