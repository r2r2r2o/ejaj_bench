# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=webforms-u-wydajnosc-strony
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
"""webforms-u-wydajnosc-strony — WebForms: strona z danymi ładuje się kilkanaście sekund

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-u-wydajnosc-strony", domain="webforms", level=6,
             tags=["statyczna"],
             title="WebForms: strona z danymi ładuje się kilkanaście sekund",
             prompt=(
                 "Strona listy z filtrami ładuje się bardzo długo, a baza jest obciążona. Opisz, "
                 "jak znaleźć przyczynę i jak uporządkować ładowanie danych."
             ),
             max_tokens=800,
             evaluator=must_have([
                 # B.2y: `log` USUNIĘTE — trafiało w „Monitoruj **query logs**",
                 # czyli w diagnostykę bazy, a nie w pomiar czasu odpowiedzi.
                 # Grupa ma wymagać POMIARU (czas/profil), nie słowa „log".
                 # B.2y: `log` USUNIĘTE — trafiało w „Monitoruj **query logs**",
                 # czyli w diagnostykę bazy, bez ani jednego pomiaru czasu.
                 # Grupa ma wymagać POMIARU (czas/profil/zmierz), nie słowa „log".
                 ["pomiar", "zmierz", "profil", "czas", "diagnostyk"],
                 ["zapytań", "zapytan", "n+1", "wielu zapytań", "wielu zapytan", "kolejnych"],
                 ["stronic", "stronicowan", "porcj", "limit", "tylko potrzebn", "tylko potrzebne"],
                 ["bufor", "cache", "pamięc podręczn", "pamiec podreczn", "raz", "wielokrotn"],
                 ["postback", "odśwież", "odswiez", "stan", "widok", "przesyłan", "przesylan"],
             ]),
             solution=(
                 "Najpierw POMIAR: czasy odpowiedzi, LOG zapytań i PROFIL, bo bez tego „optymalizuje "
                 "się” losowo. Typowe przyczyny: problem N+1 — dla każdego WIERSZA osobne "
                 "ZAPYTANIE (setki KOLEJNYCH zapytań zamiast jednego), brak STRONICOWANIA i "
                 "pobieranie całości, powtarzanie tych samych ZAPYTAŃ przy każdym POSTBACKu, "
                 "przesyłanie wielkiego STANU/WIDOKU w obie strony oraz odpytywanie bazy w "
                 "miejscach, gdzie wystarczy BUFOR. Porządkowanie: jedno zapytanie zbiorcze zamiast "
                 "wielu, PROJEKCJA tylko POTRZEBNYCH kolumn, STRONICOWANIE i LIMIT, BUFOR/"
                 "PAMIĘĆ PODRĘCZNA dla danych rzadko zmienianych, ładowanie danych tylko wtedy, "
                 "gdy trzeba (a nie przy każdym ODSWIEŻENIU), oraz indeksy pod rzeczywiste filtry. "
                 "Na końcu zmierzyć ponownie — bez porównania przed/po nie wiadomo, co pomogło."
             ),
             expect="Pomiar i log zapytań, usunięcie N+1, stronicowanie i projekcja, bufor, ograniczenie postbacku; zmierzyć przed i po.")
]


def fill() -> None:
    register(_T)
