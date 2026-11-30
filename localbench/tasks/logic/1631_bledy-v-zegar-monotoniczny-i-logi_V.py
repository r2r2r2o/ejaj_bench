# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bledy-v-zegar-monotoniczny-i-logi
# verifier_kind=abstention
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
"""bledy-v-zegar-monotoniczny-i-logi — Błędy: log z ujemnym czasem i zagubiona przyczyna (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
import time

_T: list[Task] = [
    Task(key="bledy-v-zegar-monotoniczny-i-logi", domain="bledy",
             level=5,
             title="Błędy: log z ujemnym czasem i zagubiona przyczyna (V)",
             prompt=(
                 "W logu zdarzeń jeden wpis ma czas wcześniejszy niż poprzedni, a inny różnicę "
                 "–3600 sekund. Aplikacja liczy czasy przez zegar systemowy, a serwery "
                 "synchronizują się przez NTP. Po awarii nie da się odtworzyć kolejności zdarzeń. "
                 "Wyjaśnij przyczynę i zaproponuj konstrukcję logowania. Czy lokalne liczniki i nazwy "
                 "węzłów same gwarantują fizyczną globalną kolejność?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["przestaw", "przeskok", "korekt", "odchylen", "odchylenie"],
                 ["monotoniczn", "monotoniczn", "monotonic", "clock_gettime", "monotonic clock"],
                 ["zegar ścienny", "zegara ściennego", "zegarze ściennym", "wall clock", "wall-clock"],
                 ["uporządk", "uporzadk", "sekwencj", "licznik", "lamport"],
                 ["epoch", "nanosekund", "instant", "identyfikator zdarzenia", "numer"],
             ]),
             solution=(
                 "Wina leży w użyciu ZEGARA ŚCIENNEGO (systemowego) do pomiaru kolejności i odstępów. "
                 "NTP może korygować ten zegar: małe odchylenia zwykle wędrują w czasie (slewing/smearing), "
                 "a duże mogą zostać przestawione skokiem. Stąd ujemne odstępy i wpisy „z przyszłości”; "
                 "–3600 samo w sobie nie dowodzi jednak jednego mechanizmu (możliwa np. strefa czasu lub "
                 "błędny parsowanie). Do odstępów służy ZEGAR MONOTONICZNY (`clock_gettime(CLOCK_MONOTONIC)` "
                 "w C, `time.monotonic()` / `time.monotonic_ns()` w Pythonie, `System.nanoTime` w Javie): jego "
                 "wartości nie podążają za ściennym czasem, ale mogą podlegać ZMIANIE CZĘSTOTLIWOŚCI przez NTP; "
                 "`CLOCK_MONOTONIC_RAW` zwykle nie. Nie da się go porównać bezpośrednio między maszynami ani "
                 "przeliczyć na datę. Do KOORDYNOWALNEGO porządku potrzeba własnego licznika/sekwencji i "
                 "znacznika Lamport przekazywanego w komunikatach albo centralnego durable sequencera/dziennika "
                 "z konsensusem; nazwa węzła z lokalnym licznikiem daje deterministyczny tie-break, lecz sama "
                 "nie odtwarza fizycznej kolejności zdarzeń bez znanej relacji przyczynowej ani globalnego "
                 "kontraktu. Zegar ścienny nadal warto zapisać jako epoch/datę informacyjną obok monotonic/sequence "
                 "i identyfikatora zdarzenia; do dokładnej rekonstrukcji bez komunikacji między węzłami nie ma gwarancji. "
                 "Reguła: wall mówi KIEDY według zegara odniesienia, monotoniczny ile upłynęło, a koordynowana sekwencja/dziennik "
                 "porządkuje; sama lokalna sekwencja i identyfikator zdarzenia nie gwarantują globalnej fizycznej kolejności."
             ),
             expect="NTP może korygować zegar ścienny; do odstępów użyj monotonic (z korektą częstotliwości; raw osobno), do porządku sekwencję/Lamport z komunikacją albo wspólny durable sequencer/dziennik. Zapisz też epoch/datę jako informację. Lokalny licznik i nazwa węzła nie gwarantują fizycznej globalnej kolejności.")
]


def fill() -> None:
    register(_T)
