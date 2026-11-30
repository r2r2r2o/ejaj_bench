# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-v-z-falszu-wynika-wszystko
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
"""wniosk-v-z-falszu-wynika-wszystko — Wnioskowanie: z fałszywego założenia wynika każde zdanie (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wniosk-v-z-falszu-wynika-wszystko", domain="wnioskowanie",
             level=5,
             title="Wnioskowanie: z fałszywego założenia wynika każde zdanie (V)",
             prompt=(
                 "Ktoś dowodzi: „Jeśli 2 + 2 = 5, to jestem królem”. Słuchacz oburza się, że to "
                 "bezsens. Wyjaśnij, dlaczego w logice klasycznej to zdanie jest PRAWDZIWE, "
                 "i jak to pogodzić z tym, że nie mówi nic użytecznego."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["implikacj", "implikacja", "implikacji"],
                 ["fałsz", "falsz", "fałszyw"],
                 ["prawdziw", "prawda"],
                 ["pusty", "vacuously", "w sposób próżny", "z definicji"],
                 ["tabel", "wartości logiczn", "wartosci logiczn", "0 → 1", "0 → 0", "fałsz →"],
             ]),
             solution=(
                 "W logice klasycznej IMPLIKACJA „p → q” jest fałszywa tylko w jednym przypadku: "
                 "gdy poprzednik jest PRAWDZIWY, a następnik FAŁSZYWY. Skoro „2 + 2 = 5” jest "
                 "FAŁSZEM, implikacja jest PRAWDZIWA niezależnie od tego, co stoi po prawej — "
                 "tak mówi TABELA WARTOŚCI logicznych, gdzie wiersz „fałsz → fałsz” daje "
                 "prawdę i „fałsz → prawda” też daje prawdę. Taką prawdę nazywa się PUSTĄ "
                 "(vacuously true): zdanie jest prawdziwe Z DEFINICJI, bo nie ma sytuacji, w "
                 "której mogłoby zawieść. To nie jest sztuczka — bez tej konwencji reguła "
                 "odrywania i cała matematyka przestałyby działać (np. twierdzenia o liczbach, "
                 "które nie istnieją, są prawdziwe w ten sposób). Praktyczna różnica: zdanie "
                 "jest prawdziwe jako implikacja, ale BEZUŻYTECZNE jako informacja — nic nie "
                 "mówi o świecie, bo jego założenie nigdy nie zachodzi. W sporze codziennym "
                 "ludzie używają implikacji w sensie przyczynowym („jeśli A, to Z POWODU A”), a "
                 "logika operuje tylko na prawdziwości — stąd nieporozumienie. Wniosek: z "
                 "FAŁSZYWEGO założenia wynika wszystko, więc dowód oparty na fałszywym "
                 "poprzedniku niczego nie dowodzi, choć formalnie jest poprawny."
             ),
             expect="""Implikacja z fałszywym poprzednikiem jest zawsze prawdziwa (pusta prawda) — tabela wartości, wiersze 0→0 i 0→1.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: pusty, vacuously, w sposób próżny, z definicji.""")
]


def fill() -> None:
    register(_T)
