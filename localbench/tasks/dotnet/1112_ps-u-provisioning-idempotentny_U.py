"""ps-u-provisioning-idempotentny — PowerShell: skrypt zakładający konta nie znosi drugiego uruchomienia

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ps-u-provisioning-idempotentny", domain="powershell", difficulty=5,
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
             expect="Styl deklaratywny, sprawdzenie stanu i różnice, najmniejsze uprawnienia, dry-run i raport zmian.")
]


def fill() -> None:
    register(_T)
