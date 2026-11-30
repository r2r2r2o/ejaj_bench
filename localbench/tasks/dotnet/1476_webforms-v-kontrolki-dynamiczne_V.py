# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=webforms-v-kontrolki-dynamiczne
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
"""webforms-v-kontrolki-dynamiczne — WebForms: kontrolki dodane w kodzie znikają po kliknięciu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-v-kontrolki-dynamiczne", domain="webforms", level=5,
             tags=["statyczna"],
             title="WebForms: kontrolki dodane w kodzie znikają po kliknięciu",
             prompt=(
                 "Kontrolki dodawane w kodzie są widoczne po pierwszym otwarciu strony, ale po "
                 "kliknięciu przycisku znikają, a wpisane w nich wartości giną. Wyjaśnij, dlaczego "
                 "strona ich nie pamięta, i jak to poprawić."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["odtworz", "odtworzen", "ponown", "każd", "kazd", "żądani", "zadani"],
                 ["stan", "widok", "viewstate", "utrat", "ginie", "przepad"],
                 ["faz", "etap", "init", "wczesn", "przed", "ładowan", "ladowan"],
                 ["identyfikator", "nazw", "spójn", "spojn", "ten sam", "kolejnośc", "kolejnosc"],
             ]),
             solution=(
                 "Kontrolki tworzone w kodzie nie są częścią strony z pliku, więc strona ich nie "
                 "ODTWARZA automatycznie — a skoro ich nie ma w momencie odczytu STANU i "
                 "odtworzenia, ich wartości giną. Trzeba tworzyć je PONOWNIE przy KAŻDYM ŻĄDANIU, "
                 "w odpowiednio WCZESNEJ FAZIE/ETAPIE (przed ładowaniem stanu i obsługą ZDARZEŃ), "
                 "na podstawie danych trwałych (np. liczby wierszy z bazy). Warunki: ta sama "
                 "KOLEJNOŚĆ i te same identyfikatory/NAZWY przy każdym tworzeniu, inaczej "
                 "mechanizm nie dopasuje kontrolek do zapamiętanego stanu. Wniosek: struktura "
                 "dynamiczna musi być odtwarzalna z danych, a nie tylko z pierwotnego zdarzenia; "
                 "gdy tak jest, wartości i zdarzenia przetrwają kliknięcia."
             ),
             expect="""Kontrolki trzeba odtwarzać przy każdym żądaniu w wczesnej fazie, w tej samej kolejności i z tymi samymi identyfikatorami.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: stan, widok, viewstate, utrat, ginie, przepad.""")
]


def fill() -> None:
    register(_T)
