"""ps-h-blad-nie-zatrzymuje — PowerShell: skrypt kończy się sukcesem mimo błędów w środku

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ps-h-blad-nie-zatrzymuje", domain="powershell", difficulty=3,
             tags=["edge", "statyczna"],
             title="PowerShell: skrypt kończy się sukcesem mimo błędów w środku",
             prompt=(
                 "Skrypt wypisuje kilka czerwonych komunikatów, a mimo to proces kończy się "
                 "kodem sukcesu i potok wdrażania idzie dalej. Wyjaśnij, jakie rodzaje błędów "
                 "występują i jak wymusić przerwanie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["nieprzerywaj", "nieprzerywajac", "non-terminating", "nie zatrzym", "kontynuuj", "ostrzeżen", "ostrzezen"],
                 ["przerywaj", "przerywajac", "terminating", "zatrzym", "przerwij", "wyjątek", "wyjatek"],
                 ["kod", "exit", "wyjścia", "wyjscia", "status", "sukces", "zero", "0"],
                 ["preferencj", "erroraction", "stop", "tryb", "globaln", "na cały skrypt", "na caly skrypt"],
             ]),
             solution=(
                 "Polecenia mają dwa rodzaje błędów: PRZERYWAJĄCE, które kończą dane polecenie i "
                 "lecą jako WYJĄTEK, oraz NIEPRZERYWAJĄCE, które tylko wypisują komunikat i "
                 "idą dalej. Domyślnie większość to te drugie, więc skrypt kończy się KODEM "
                 "SUKCESU (zero), a potok wdrażania uznaje, że wszystko się udało. Naprawa: "
                 "ustawić PREFERENCJĘ zachowania błędów na „zatrzymaj” (w całym skrypcie na "
                 "początku, najlepiej w trybie ścisłym), opakować krytyczne kroki w obsługę "
                 "WYJĄTKÓW i jawnie ustawiać KOD WYJŚCIA przy wyjściu. Dodatkowo warto "
                 "uruchamiać w trybie, który niekontynuuje po żadnym błędzie, żeby cicha awaria "
                 "była niemożliwa — w automatyzacji to różnica między „działa” a „wygląda, że "
                 "działa”."
             ),
             expect="Błędy nieprzerywające nie zmieniają kodu wyjścia; ustawić ErrorAction stop i jawny kod wyjścia.")
]


def fill() -> None:
    register(_T)
