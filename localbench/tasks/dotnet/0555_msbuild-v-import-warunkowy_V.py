"""msbuild-v-import-warunkowy — MSBuild: import działa lokalnie, a psuje budowanie na serwerze

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="msbuild-v-import-warunkowy", domain="msbuild", difficulty=4,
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
