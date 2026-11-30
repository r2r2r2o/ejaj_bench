# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=terraform-v-sekret-w-stanie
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
"""terraform-v-sekret-w-stanie — Terraform: hasło widoczne w stanie (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="terraform-v-sekret-w-stanie", domain="terraform", level=5, tags=["statyczna"],
             title="Terraform: hasło widoczne w stanie (very hard)",
             prompt=(
                 "Hasło do bazy wygenerowane w Terraform leży jawnym tekstem w pliku stanu. "
                 "Wyjaśnij dlaczego i jak ograniczyć ekspozycję."
             ),
             max_tokens=600,
             # F0402: referencja ID/ARN (bezpieczna) to nie to samo co pobranie
             # PLAINTEXTU do zwykłego atrybutu (nadal ląduje w stanie) — stąd g6.
             evaluator=must_have([
                 ["stan", "state", "tfstate"],
                 ["jawn", "plain", "niezaszyfrowan", "niezaszyfrow", "czysty tekst", "plaintext"],
                 ["sensitive", "wrażliw", "wrazliw", "maskuje", "ukrywa", "redakcj"],
                 ["secrets manager", "vault", "ssm", "zewnętrzn", "zewnetrzn", "generuj poza",
                  "arn", "identyfikator"],
                 ["szyfrowan", "szyfrowanie", "kms", "dostęp", "dostep"],
                 ["secret_string", "secret string", "nadal w stanie", "ląduje w stanie",
                  "laduje w stanie", "zapisuje wartość w stanie", "do zwykłego atrybutu",
                  "do zwyklego atrybutu", "pobranie plaintextu", "pobranie wartości",
                  "pobranie wartosci"],
             ]),
             solution=(
                 "Plik STANU przechowuje wartości atrybutów JAWNIE — `sensitive = true` tylko "
                 "MASKUJE je w wyjściu, nie szyfruje stanu. Ograniczenie ekspozycji: generować "
                 "hasła POZA Terraformem (SECRETS MANAGER/Vault/SSM) i referencjonować tylko "
                 "IDENTYFIKATOR (ARN/nazwę) — natomiast pobranie PLAINTEXTU (`secret_string` "
                 "z data source) do zwykłego atrybutu `password` nadal ZAPISUJE wartość W STANIE; "
                 "SZYFROWAĆ backend (KMS, SSE) i ograniczać DOSTĘP do stanu jak do sekretu."
             ),
             expect="""Stan trzyma jawnie; sensitive maskuje — referencjonuj ID/ARN, nie pobieraj plaintextu do atrybutu; Vault/SSM + KMS.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: secret_string, secret string, nadal w stanie, ląduje w stanie, laduje w stanie, zapisuje wartość w stanie, do zwykłego atrybutu, do zwyklego atrybutu, pobranie plaintextu, pobranie wartości, pobranie wartosci.""")
]


def fill() -> None:
    register(_T)
