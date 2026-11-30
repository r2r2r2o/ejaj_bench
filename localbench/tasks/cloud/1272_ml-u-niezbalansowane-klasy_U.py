# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ml-u-niezbalansowane-klasy
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""ml-u-niezbalansowane-klasy — ML: 99% dokładności przy niezbalansowanych klasach (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ml-u-niezbalansowane-klasy", domain="ml",
             level=6, tags=["statyczna"],
             title="ML: 99% dokładności i bezużyteczny model (U)",
             prompt=(
                 "Model wykrywający oszustwa ma dokładność 99% na zbiorze, w którym 1% transakcji "
                 "to oszustwa. Zespół jest zadowolony. Oceń ten wynik, policz, ile daje model "
                 "„zawsze mów NIE”, i wyjaśnij, jakiej miary użyć zamiast dokładności."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["99%", "99%", "0,99", "taką samą", "taka sama", "tyle samo"],
                 ["nic nie robi", "nie robi nic", "zawsze", "wszystko na", "wszystkie jako",
                  "trywialn"],
                 ["precyzj", "precyzji", "czułoś", "czulos", "recall", "przywołani", "przywolani"],
                 ["fałszyw", "falszyw", "false positive", "błędnie oznacz", "blednie oznacz"],
                 ["auc", "pr", "krzywa", "f1", "macierz pomyłek", "macierz pomylek"],
             ]),
             solution=(
                 "Model o dokładności 99% jest tu BEZUŻYTECZNY albo niewiele lepszy: klasyczny "
                 "model „zawsze mów NIE” (niczego nie wykrywa) też ma 99% DOKŁADNOŚCI, bo 99% "
                 "transakcji jest legalnych. Dokładność miesza oba typy błędów i przy "
                 "niezbalansowaniu nagradza ignorowanie rzadkiej klasy. Potrzebne miary: "
                 "PREcyzja (ile z oznaczonych jest naprawdę oszustwami), CZUŁOŚĆ / RECALL (ile "
                 "oszustw złapano), ich kombinacja (F1), a przede wszystkim krzywa PRECYZJA–"
                 "CZUŁOŚĆ (PR) i macierz POMYŁEK z konkretnymi kosztami. Praktycznie: przy 1% "
                 "oszustw model oznaczający 100 transakcji, z których 50 to oszustwa, ma "
                 "precyzję 50% i czułość 50% — i to jest realna informacja. Trzeba też "
                 "zdecydować, który błąd jest droższy: FAŁSZYWY alarm blokuje uczciwego klienta, "
                 "a przeoczenie kosztuje stratę; próg decyzyjny wynika z KOSZTÓW, nie z "
                 "dokładności. Dodatkowo: przy takim niezbalansowaniu zbioru trzeba używać "
                 "straty ważonej, resamplingu albo modeli z hierarchią, a AUC ROC bywa "
                 "optymistyczne — lepsza jest AUC PR. Zasada: dokładność jest poprawną miarą "
                 "tylko przy zbalansowanych klasach i równych kosztach błędów."
             ),
             expect="Trywialny model „zawsze NIE” też ma 99%; trzeba precyzji, czułości, macierzy "
                    "pomyłek i krzywej PR, decyzja wg kosztów.")
]


def fill() -> None:
    register(_T)
