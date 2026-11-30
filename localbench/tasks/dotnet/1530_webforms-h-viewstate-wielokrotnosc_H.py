# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=webforms-h-viewstate-wielokrotnosc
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
"""webforms-h-viewstate-wielokrotnosc — WebForms: ViewState a cykl życia (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='webforms-h-viewstate-wielokrotnosc', domain='webforms', level=4, tags=["edge", "statyczna"],
             title='WebForms: ViewState a cykl życia (H)',
             prompt='Wartość ustawiona w Page_Load przy każdym odświeżeniu nadpisuje to, co użytkownik wpisał w polu. Jaki etap cyklu życia jest przyczyną?',
             max_tokens=900,
             evaluator=must_have([
                 ['viewstate', 'view state', 'stan widoku'],
                 ['loadviewstate', 'load view state', 'postback', 'odtworzen'],
                 ['w page_load', 'przed zdarzeniem', 'loadviewstate', 'odtwarza stan'],
                 ['ispostback', 'is postback', '!ispostback'],
             ]),
             solution='Przy ODPOWIEDZI na zdarzenie (POSTBACK) WebForms najpierw odtwarza stan kontrolek z VIEWSTATE (etap LoadViewState), POTEM wykonuje Page_Load, a dopiero na końcu podnosi ZDARZENIA kontrolki (Click, TextChanged). Kod w Page_Load, który bezwarunkowo ustawia wartość pola, nadpisuje to, co użytkownik wpisał — bo działa po odtworzeniu stanu, a przed zdarzeniem. Rozwiązanie: inicjalizuj dane tylko przy PIERWSZYM żądaniu — „if (!IsPostBack) { ... }” — a odczytuj wartości w obsłudze zdarzenia, nie w Page_Load. Dodatkowa pułapka: zmiana właściwości kontrolki w Page_Load przy postbacku jest i tak odtwarzana z ViewState przy następnym żądaniu, jeśli ViewState jest włączony — więc „ustawiam co żądanie, a i tak wraca stara wartość” to ten sam mechanizm.',
             expect='Przy postbacku ViewState jest odtwarzany PRZED Page_Load, więc bezwarunkowe ustawienie w Load nadpisuje wpis użytkownika. Inicjalizuj tylko gdy !IsPostBack.')
]


def fill() -> None:
    register(_T)
