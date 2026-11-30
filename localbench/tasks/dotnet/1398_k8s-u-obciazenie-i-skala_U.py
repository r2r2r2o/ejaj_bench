# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=k8s-u-obciazenie-i-skala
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
"""k8s-u-obciazenie-i-skala — Kubernetes: automatyczne skalowanie nie nadąża za ruchem

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-u-obciazenie-i-skala", domain="kubernetes", level=6,
             tags=["statyczna"],
             title="Kubernetes: automatyczne skalowanie nie nadąża za ruchem",
             prompt=(
                 "Automatyczne skalowanie dodaje zasoby dopiero po tym, jak usługa już się "
                 "dusi, a po szczycie trzyma nadmiar przez długi czas. Opisz, jak działa pętla "
                 "sterowania i co parametrami można poprawić, a czego nie da się naprawić."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["pętl", "petl", "okres", "interwał", "interwal", "co ile", "opóźnien", "opoznien"],
                 ["procesor", "pamięc", "pamiec", "użycie", "uzycie", "metryk", "wskaźnik", "wskaznik", "sygnał", "sygnal"],
                 ["próg", "prog", "cel", "docelow", "histereza", "stabilizacj", "zapobiegaj", "oscylacj"],
                 ["rozgrzew", "start", "uruchomien", "gotowośc", "gotowosc", "minut", "sekund", "narzut"],
                 ["kolejk", "liczba oczekuj", "liczba oczekuj", "zadań w kolejce", "zadan w kolejce", "zdarzeni", "metryk własn", "metryk wlasn"],
             ]),
             solution=(
                 "Skalowanie to PĘTLA STEROWANIA: co jakiś INTERWAŁ odczytuje METRYKĘ "
                 "(najczęściej użycie PROCESORA), porównuje z PROGIEM i zmienia liczbę kopii. "
                 "Stąd dwa objawy: opóźnienie reakcji (jeden lub dwa OKRESY, zanim metryka "
                 "odzwierciedli ruch) i długie trzymanie nadmiaru (potrzebna STABILIZACJA i "
                 "HISTEREZA, żeby nie oscylować, ale to spowalnia zejście). Co da się poprawić "
                 "parametrami: krótszy interwał, niższy próg, szybsze zejście, więcej gotowych "
                 "kopii na start (minimum). Czego nie da się naprawić: (1) NARZUT ROZGRZEWANIA "
                 "— nowa kopia dojrzewa dziesiątki sekund, więc przy gwałtownym szczycie zawsze "
                 "będzie opóźnienie; (2) metryka procesora jest opóźnionym wskaźnikiem dla usług "
                 "czekających na wejście–wyjście — lepiej skalować po DŁUGOŚCI KOLEJKI albo "
                 "metryce własnej; (3) skalowanie nie pomoże, jeśli wąskim gardłem jest baza. "
                 "Wniosek: planować zapas i skalowanie wyprzedzające (harmonogram), a nie liczyć "
                 "na reakcję w sekundach."
             ),
             expect="""Pętla co interwał po metryce procesora; krótszy interwał i próg, ale narzut rozgrzewania i opóźniona metryka.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kolejk, liczba oczekuj, liczba oczekuj, zadań w kolejce, zadan w kolejce, zdarzeni, metryk własn, metryk wlasn.""")
]


def fill() -> None:
    register(_T)
