# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=android-v-uprawnienia-odmowa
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
"""android-v-uprawnienia-odmowa — Android: użytkownik odmówił uprawnienia na stałe

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-v-uprawnienia-odmowa", domain="android", level=5,
             tags=["statyczna"],
             title="Android: użytkownik odmówił uprawnienia na stałe",
             prompt=(
                 "Aplikacja prosi o dostęp do aparatu; po odmowie kolejne żądanie nie pokazuje "
                 "nawet okna dialogowego. Wyjaśnij, jak rozpoznać ten stan i co pokazać użytkownikowi."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["shouldshowrequestpermissionrationale", "rationale", "uzasadnien"],
                 ["nie pyta", "nie pokazuj", "trwale", "na stałe", "don't ask", "system nie"],
                 ["ustawien", "settings", "action_application", "ekran aplikacji"],
                 ["uzasadnien", "wyjaśnij", "po co", "celu"],
                 ["pierwsz", "przed", "przed prosb", "przed prośb", "kontekst"],
             ]),
             solution=(
                 "Po trwałej odmowie system NIE POKAZUJE już okna — żądanie wraca natychmiast z "
                 "odmową. Rozpoznanie: SHOULD SHOW REQUEST PERMISSION RATIONALE zwraca FALSE "
                 "mimo wcześniejszej prośby, co oznacza „don't ask again”. Wtedy nie ponawiamy "
                 "żądania, tylko pokazujemy UZASADNIENIE i kierujemy do USTAWIEŃ (ACTION_APPLICATION_"
                 "DETAILS_SETTINGS). Najlepsza praktyka: RATIONALe PRZED pierwszą prośbą, w "
                 "kontekście akcji, którą użytkownik właśnie wykonał."
             ),
             expect="""Rationale zwraca false; uzasadnienie i przekierowanie do ustawień.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie pyta, nie pokazuj, trwale, na stałe, don't ask, system nie, pierwsz, przed, przed prosb, przed prośb, kontekst.""")
]


def fill() -> None:
    register(_T)
