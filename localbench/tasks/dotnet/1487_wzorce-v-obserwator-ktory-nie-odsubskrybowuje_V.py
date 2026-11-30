# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wzorce-v-obserwator-ktory-nie-odsubskrybowuje
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""wzorce-v-obserwator-ktory-nie-odsubskrybowuje — Wzorce: obserwator, który nigdy nie znika (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wzorce-v-obserwator-ktory-nie-odsubskrybowuje", domain="wzorce", level=5,
             tags=["edge"],
             title="Wzorce: obserwator, który nigdy nie znika (V)",
             prompt=(
                 "Aplikacja używa wzorca obserwator: obiekty widoków zapisują się do zdarzeń modelu. "
                 "Po kilku godzinach pracy pamięć rośnie, a zamknięte okna nadal reagują na "
                 "zdarzenia. Wyjaśnij przyczynę i jak temu zapobiec systemowo."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["referencj", "odwołan", "utrzymuje", "trzyma", "nie zwalnia", "nie zwalnia"],
                 ["wyciek", "wycieka", "rośnie", "rosnie", "nigdy nie", "nie ginie"],
                 ["odsubskryb", "odpisz", "wypisz", "unsubscribe", "detach", "remove", "usunięc", "usuniecie"],
                 ["cykl", "cykliczn", "siln", "silne", "słab", "slab", "weak"],
                 ["czas życia", "czas zycia", "cykl życia", "cykl zycia", "zakres", "scope", "właściciel", "wlasciciel"],
             ]),
             solution=(
                 "Model trzyma LISTĘ OBSERWATORÓW — czyli SILNE REFERENCJE do widoków — i "
                 "NIE ZWALNIA ich, dopóki sam żyje. Widok zamknięty znika z ekranu, ale obiekt "
                 "nadal wisi w rejestrze, więc (a) pamięć ROŚNIE w czasie (WYCIEK), (b) zamknięte "
                 "okna dalej dostają zdarzenia i reagują. Systemowe rozwiązania: (1) para "
                 "ODSUB SKRYBUJ/attach-detach wywoływana deterministycznie, najlepiej w miejscu "
                 "końca CZASU ŻYCIA obiektu (`dispose`, blok `using`/`with`); "
                 "(2) referencje SŁABE (`weak_ptr`, `WeakReference`) po stronie podmiotu — "
                 "obserwator znika sam, gdy nikt inny go nie trzyma; (3) jawny WŁAŚCICIEL "
                 "subskrypcji i zwalnianie w jego ZAKRESIE. Tracing GC może zebrać "
                 "nieosiągalny cykl silnych referencji; problemem jest ścieżka od korzenia "
                 "GC przez żyjący model do widoku. Samo liczenie referencji bez detekcji cykli "
                 "ma inne ograniczenia."
             ),
             expect="Podmiot trzyma silne referencje do obserwatorów → wyciek i martwe reakcje; "
                    "potrzebny detach/dispose, weak reference, jawny właściciel.")
]


def fill() -> None:
    register(_T)
