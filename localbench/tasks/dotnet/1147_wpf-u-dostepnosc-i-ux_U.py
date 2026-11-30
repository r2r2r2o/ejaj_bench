# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wpf-u-dostepnosc-i-ux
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
"""wpf-u-dostepnosc-i-ux — WPF: aplikacja nie działa z klawiaturą i czytnikiem ekranu

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wpf-u-dostepnosc-i-ux", domain="wpf", level=6,
             tags=["statyczna"],
             title="WPF: aplikacja nie działa z klawiaturą i czytnikiem ekranu",
             prompt=(
                 "Użytkownicy zgłaszają, że nie da się obsłużyć aplikacji bez myszy, a czytnik "
                 "ekranu czyta niemal wszystko jako jeden przycisk. Opisz, co trzeba poprawić i "
                 "jak włączyć to do procesu pracy."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["klawiatur", "tab", "skrót", "skrot", "fokus", "kolejnośc", "kolejnosc"],
                 ["czytnik", "ekranu", "nazw", "etykiet", "opis", "rola", "dostępn"],
                 ["kontrast", "kolor", "czcionk", "rozmiar", "skalowan", "motyw"],
                 ["kontrol", "sprawdzen", "test", "przegląd", "przeglad", "narzędzi", "narzedzi"],
                 ["wymagan", "polityk", "standard", "proces", "zespoł", "zespol", "przegląd"],
             ]),
             solution=(
                 "Trzy obszary. KLASKI: pełna obsługa KLAWIATURĄ — logiczna KOLEJNOŚĆ przechodzenia "
                 "(TAB), widoczny FOKUS, SKRÓTY dla najważniejszych akcji, brak pułapek. CZYTNIK "
                 "EKRANU: każdy element musi mieć NAZWĘ/ETYKIETĘ, OPIS i właściwą ROLĘ, a grupy "
                 "porządek logiczny — inaczej wszystko czyta się jako jedna kontrolka. WYGLĄD: "
                 "KONTRAST, ROZMIAR CZCIONKI, SKALOWANIE, obsługa MOTYWU i niepoleganie wyłącznie "
                 "na KOLORZE. Proces: DOSTĘPNOŚĆ jako WYMAGANIE w kryteriach przyjęcia, "
                 "automatyczne i ręczne SPRAWDZENIA (NARZĘDZIA + test z czytnikiem), PRZEGLĄD przy "
                 "każdej zmianie widoku i STANDARD w zespole. Wniosek: dostępność nie jest "
                 "dodatkiem na koniec — jeśli nie ma jej w PROCESIE, zawsze zabraknie czasu."
             ),
             expect="Klawiatura z fokusem i skrótami, nazwy/role dla czytnika, kontrast i skalowanie, sprawdzenia i wymaganie w procesie.")
]


def fill() -> None:
    register(_T)
