"""gcp-h-klucz-konta-serwisowego — GCP: aplikacja działa po utworzeniu klucza JSON (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-h-klucz-konta-serwisowego", domain="gcp", difficulty=3,
             tags=["statyczna", "edge"],
             title="GCP: aplikacja działa po utworzeniu klucza JSON (H)",
             prompt=(
                 "Aplikacja na Compute Engine nie mogła się uwierzytelnić do Cloud Storage, więc "
                 "zespół utworzył klucz konta serwisowego, wgrał JSON na maszynę i wszystko "
                 "zadziałało. Wyjaśnij, co poszło nie tak pierwotnie i dlaczego to rozwiązanie "
                 "jest gorsze."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["zakres", "scope", "ograniczon", "uprawnien", "uprawnień", "rol"],
                 ["konto serwisow", "service account", "domyśln", "domysln", "przypisan", "przypisane"],
                 ["klucz", "json", "sekret", "wyciek", "wycieka", "rotacj"],
                 ["tożsamoś", "tozsamosc", "workload identity", "federacj", "federac", "metadan",
                  "token", "bezkluczow"],
                 ["co najmniej", "zasad", "najmniejszych uprawnie", "least privilege", "nadmiarow"],
             ]),
             solution=(
                 "Z samych objawów nie znamy przyczyny: sprawdź, czy maszyna ma "
                 "przypisane KONTO SERWISOWE, jego ROLE IAM na bucketcie i ZAKRES "
                 "OAuth (scope) instancji. Obie warstwy muszą pozwalać na dostęp; "
                 "dodanie roli nie poszerzy niewystarczającego scope. Napraw brakującą "
                 "tożsamość, rolę lub scope zgodnie z potrzebą, stosując zasadę "
                 "NAJMNIEJSZYCH UPRAWNIEŃ. Użyj ADC i krótkotrwałego TOKENU z METADANYCH. "
                 "KLUCZ JSON jest długotrwałym sekretem, grozi WYCIEKIEM i wymaga ROTACJI."
             ),
             expect="Sprawdź konto, role IAM i scope VM; metadane zamiast klucza JSON.")
]


def fill() -> None:
    register(_T)
