# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=msbuild-v-import-warunkowy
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
"""msbuild-v-import-warunkowy — MSBuild: import działa lokalnie, a psuje budowanie na serwerze

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="msbuild-v-import-warunkowy", domain="msbuild", level=5,
             tags=["statyczna"],
             title="MSBuild: import działa lokalnie, a psuje budowanie na serwerze",
             prompt=(
                 "Projekt dołącza definicje z katalogu użytkownika; lokalnie wszystko działa, na "
                 "serwerze budowanie się wywala. Wyjaśnij, dlaczego to ryzykowne, i jak "
                 "zaprojektować konfigurację przenośną."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["ścieżk", "sciezk", "bezwzględn", "bezwzgledn", "absolutn", "profil", "domow", "dysk lokalny"],
                 ["brak pliku", "nie istnieje", "nie ma pliku", "błąd importu", "blad importu", "przerywa import"],
                 ["warunk", "condition", "istnieje", "exists", "opcjonaln", "sprawdź", "sprawdz"],
                 ["względn", "wzgledn", "repozytori", "korzeń", "korzen", "zmienn", "środowisk", "srodowisk"],
             ]),
             solution=(
                 "Import z BEZWZGLĘDNĄ ŚCIEŻKĄ (katalog PROFILU, dysk lokalny) zakłada maszynę "
                 "autora. Na serwerze plik NIE ISTNIEJE, a import bez WARUNKU przerywa "
                 "budowanie BŁĘDEM, zanim cokolwiek się zbuduje. Projekt przenośny: ścieżki "
                 "WZGLĘDNE od pliku projektu albo od KORZENIA repozytorium, a importy zewnętrzne "
                 "ZAWSZE warunkowe (sprawdzanie istnienia) — wtedy brak pliku nie zabija "
                 "budowania. Ustawienia osobiste wynosi się do pliku lokalnego, który nie jest "
                 "wersjonowany, a wartości zależne od maszyny podaje się przez ZMIENNE "
                 "ŚRODOWISKA. Dodatkowo warto uruchamiać budowanie w czystym środowisku w "
                 "procesie ciągłej integracji, bo to jedyny sposób, by takie zależności wykryć "
                 "przed wdrożeniem."
             ),
             expect="Bezwzględna ścieżka nie istnieje na serwerze i przerywa import; ścieżki względne i import warunkowy.")
]


def fill() -> None:
    register(_T)
