# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ps-u-provisioning-idempotentny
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
"""ps-u-provisioning-idempotentny — PowerShell: skrypt zakładający konta nie znosi drugiego uruchomienia

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ps-u-provisioning-idempotentny", domain="powershell", level=6,
             tags=["statyczna"],
             title="PowerShell: skrypt zakładający konta nie znosi drugiego uruchomienia",
             prompt=(
                 "Skrypt zakłada konta i grupy na serwerach; przy kolejnym uruchomieniu zgłasza "
                 "usterki i tworzy duplikaty. Opisz, jak go przepisać, żeby powtarzanie było "
                 "bezpieczne, i jak zweryfikować efekt."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["idempotentn", "wielokrotn", "powtórn", "powtorn", "stan", "pożądan", "pozadan", "deklaratyw"],
                 ["sprawdź", "sprawdz", "porównaj", "porownaj", "różnic", "roznicy", "czy istnieje", "obecn"],
                 ["wpis", "konto", "grupa", "zasob", "obiekt", "rekord"],
                 ["uprawnie", "rol", "dostęp", "dostep", "najmniejsz", "least"],
                 ["log", "raport", "dry-run", "podsumowan", "wynik", "zmian"],
             ]),
             solution=(
                 "Przepisać na styl DEKLARATYWNY: opisać POŻĄDANY STAN obiektów, a skrypt ma go "
                 "osiągnąć, nie „wykonać polecenia”. W praktyce: najpierw SPRAWDZIĆ, CZY ISTNIEJE "
                 "dany OBIEKT, PORÓWNAĆ go z opisem i zastosować tylko RÓŻNICE — wtedy każde "
                 "kolejne uruchomienie jest IDEMPOTENTNE i nie tworzy duplikatów. Konieczne: "
                 "UPRAWNIENIA w duchu NAJMNIEJSZYCH potrzebnych (skrypt nie powinien być "
                 "administratorem wszystkiego), tryb DRY-RUN/RAPORT „co by się zmieniło” przed "
                 "wprowadzeniem zmian, LOG i PODSUMOWANIE wykonanych ZMIAN oraz WYNIK końcowy. "
                 "Weryfikacja: uruchomić dwukrotnie i sprawdzić, że drugi przebieg nie zgłasza "
                 "błędów ani nie tworzy obiektów; objąć to testem w potoku. Uwaga: stan trzeba "
                 "mierzyć na obiekcie, a nie na podstawie odpowiedzi polecenia — część poleceń "
                 "zwraca „sukces” mimo braku zmiany."
             ),
             expect="""Styl deklaratywny, sprawdzenie stanu i różnice, najmniejsze uprawnienia, dry-run i raport zmian.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wpis, konto, grupa, zasob, obiekt, rekord.""")
]


def fill() -> None:
    register(_T)
