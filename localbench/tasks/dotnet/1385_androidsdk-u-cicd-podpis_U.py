# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=androidsdk-u-cicd-podpis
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
"""androidsdk-u-cicd-podpis — Android SDK: podpisywanie w potoku CI

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-u-cicd-podpis", domain="androidsdk", level=6,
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
             expect="""Keystore w sekretach, wersjonowanie i backup, weryfikacja odcisku, odtwarzalność.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wersjowanie, przechowywanie, backup klucza, kopi, utrat.""")
]


def fill() -> None:
    register(_T)
