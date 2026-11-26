"""androidsdk-u-cicd-podpis — Android SDK: podpisywanie w potoku CI

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-u-cicd-podpis", domain="androidsdk", difficulty=5,
             tags=["statyczna"],
             title="Android SDK: podpisywanie w potoku CI",
             prompt=(
                 "Budowanie w chmurze wymaga podpisania artefaktu kluczem, którego nie wolno "
                 "wpisać do repozytorium. Opisz bezpieczny sposób i konsekwencje dla odtwarzalności."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["keystore", "magazyn klucz", "klucz podpisuj", "signingconfig"],
                 ["sekret", "secret", "zmienn", "environment", "vault", "sejf"],
                 ["wersjowanie", "przechowywanie", "backup klucza", "kopi", "utrat"],
                 ["hash", "sha", "odcisk", "fingerprint", "weryfikacj"],
                 ["odtwarzaln", "reproducib", "ten sam artefakt", "determinist", "cache"],
             ]),
             solution=(
                 "Klucz (KEYSTORE + hasła) trzyma się w SEKRETACH potoku (zmienne środowiskowe, "
                 "Vault), nigdy w repozytorium; plik keystore wstrzykuje się do builda i podaje "
                 "przez SIGNINGCONFIG z wartości z sekretów. Konsekwencje: (1) trzeba WERSJONOWAĆ "
                 "i BACKUPOWAĆ keystore. Przy Play App Signing utracony klucz upload można "
                 "zresetować, bo Google zarządza kluczem podpisującym aplikację; bez takiego "
                 "zarządzania utrata jedynego klucza podpisującego może uniemożliwić aktualizacje; "
                 "(2) artefakt ma stały ODCISK (SHA/ FINGERPRINT) klucza, więc weryfikacja "
                 "podpisu jest częścią potoku; (3) ODTWARZALNOŚĆ wymaga przypięcia wersji "
                 "narzędzi i CACHE, bo inaczej ten sam commit daje inny plik."
             ),
             expect="Keystore w sekretach, wersjonowanie i backup, weryfikacja odcisku, odtwarzalność.")
]


def fill() -> None:
    register(_T)
