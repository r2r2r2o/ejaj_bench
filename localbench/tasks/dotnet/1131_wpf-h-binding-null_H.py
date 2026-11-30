# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wpf-h-binding-null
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
"""wpf-h-binding-null — WPF: powiązanie nie działa i nie ma błędu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wpf-h-binding-null", domain="wpf", level=4,
             tags=["edge", "statyczna"],
             title="WPF: powiązanie nie działa i nie ma błędu",
             prompt=(
                 "Widok jest powiązany z właściwością, ale nic się nie pokazuje, a aplikacja nie "
                 "zgłasza wyjątku. Wyjaśnij, jak ustalić, dlaczego powiązanie nie dostarcza "
                 "danych, i jakie są najczęstsze przyczyny."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["śledzen", "sledzen", "diagnostyk", "poziom", "log", "wyjści", "wyjsc"],
                 ["ścieżk", "sciez", "nazw", "literówk", "literowk", "wielk", "wlasciwosc"],
                 ["kontekst", "datacontext", "źródł", "zrodl", "ustawion", "dziedziczon"],
                 ["tryb", "binding", "domyśln", "oneway", "twoway", "powiadomien"],
             ]),
             solution=(
                 "Powiązania nie rzucają wyjątków, tylko piszą DIAGNOSTYKĘ do LOGU/WYJŚCIA "
                 "debugowania na określonym POZIOMIE ŚLEDZENIA — to pierwsze miejsce, gdzie widać "
                 "przyczynę. Najczęstsze: (1) zła ŚCIEŻKA/NAZWA (LITERÓWKA, inna wielkość liter "
                 "przy błędzie w nazwie) albo właściwość niepubliczna; (2) brak KONTEKSTU/ŹRÓDŁA — "
                 "nie ustawiony lub nadpisany niżej w drzewie, mimo DZIEDZICZENIA; (3) właściwość "
                 "nie istnieje w chwili wiązania; (4) TRYB wiązania i brak POWIADOMIEŃ. Praktyka: "
                 "włączyć śledzenie wiązań w konfiguracji, sprawdzić wynik diagnostyki, potem "
                 "kolejno źródło, ścieżkę i tryb. Wniosek: „ciche” wiązanie jest ciche tylko do "
                 "momentu włączenia diagnostyki."
             ),
             expect="Śledzenie wiązań w logu/wyjściu; typowe: zła ścieżka/nazwa, brak DataContext, tryb i powiadomienia.")
]


def fill() -> None:
    register(_T)
