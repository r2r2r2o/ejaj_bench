# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mvvm-u-dwukierunkowe-wiazanie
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
"""mvvm-u-dwukierunkowe-wiazanie — MVVM: edycja pola raz trafia do modelu, raz nie

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-u-dwukierunkowe-wiazanie", domain="mvvm", level=6,
             tags=["statyczna"],
             title="MVVM: edycja pola raz trafia do modelu, raz nie",
             prompt=(
                 "Pole tekstowe jest powiązane dwukierunkowo, ale wartość trafia do modelu tylko "
                 "po opuszczeniu pola, a przy innym sposobie zamknięcia ekranu przepada. Opisz, "
                 "kiedy wiązanie przenosi wartość i jak to kontrolować."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["tryb wiązan", "tryb wiazan", "mode", "twoway", "jednokierunk", "aktualizacj"],
                 ["moment", "utrata", "fokus", "nacisn", "przycisk", "enter", "zmiana", "na bieżąco", "na biezaco"],
                 ["utrat", "przepad", "nie zapisan", "nie zatwierdzon", "nie zatwierdzon", "porzuc", "zamknięc", "zamkniec"],
                 ["jaw", "wymuś", "wymus", "zatwierdź", "zatwierdz", "przenieś", "przenies", "odczytaj wartość", "odczytaj wartosc"],
                 ["walidacj", "sprawdzen", "błąd", "blad", "niepoprawn", "przed zapisem", "przed zapisem"],
             ]),
             solution=(
                 "Wiązanie ma TRYB i MOMENT AKTUALIZACJI: domyślnie dwukierunkowe przenosi wartość "
                 "przy zmianie zawartości albo przy UTRACIE fokusu — zależnie od ustawienia "
                 "pola. Jeśli wartość idzie do modelu dopiero po OPUSZCZENIU pola, to zamknięcie "
                 "ekranu przyciskiem (bez opuszczenia) kończy się UTRATĄ wpisanej treści. "
                 "Kontrola: ustawić tryb jawne (dwukierunkowy) i moment aktualizacji na każdą "
                 "zmianę, jeśli potrzebna reakcja NA BIEŻĄCO, albo WYMUSIĆ zatwierdzenie "
                 "wartości przy akcji zapisu — wtedy przed zapisem trzeba ODCZYTAĆ wartość z "
                 "kontrolki. Trzecia rzecz: WALIDACJA. Przy aktualizacji na każdą zmianę "
                 "użytkownik widzi BŁĄD natychmiast, przy aktualizacji po opuszczeniu — dopiero "
                 "po wyjściu z pola; wybór wpływa na to, kiedy blokada zapisu staje się "
                 "zrozumiała. Zasada: dla każdego pola decyzja o trybie i momencie jest "
                 "świadoma, a akcja zapisu nie może polegać na tym, że fokus zdążył się zmienić."
             ),
             expect="""Tryb i moment aktualizacji wiązania; przy zapisie wymusić przeniesienie wartości, walidacja zależna od momentu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: utrat, przepad, nie zapisan, nie zatwierdzon, nie zatwierdzon, porzuc, zamknięc, zamkniec.""")
]


def fill() -> None:
    register(_T)
