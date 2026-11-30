# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=k8s-u-dostep-do-sekretow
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
"""k8s-u-dostep-do-sekretow — Kubernetes: sekrety widzi każdy w przestrzeni nazw

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-u-dostep-do-sekretow", domain="kubernetes", level=6,
             tags=["statyczna"],
             title="Kubernetes: sekrety widzi każdy w przestrzeni nazw",
             prompt=(
                 "Sekrety są przechowywane jako osobne zasoby, ale każdy, kto może tworzyć "
                 "zasoby w przestrzeni nazw, potrafi je odczytać i uruchomić własny kod. "
                 "Opisz model ochrony sekretów i jego granice."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["uprawnie", "rol", "rbac", "dostęp", "dostep", "polityk", "przywilej"],
                 ["get", "list", "wyświetl", "wyświetlenie", "podgląd", "podglad", "nie szyfruje", "base64"],
                 ["podstaw", "pods", "pośredni", "posredni", "własny zasób", "wlasny zasob", "wstrzykn"],
                 ["szyfrowan", "szyfrowanie", "w spoczynku", "magazyn", "zewnętrzn", "zewnetrzn", "vault", "kms"],
                 ["zakres", "przestrzeń nazw", "przestrzen nazw", "rozdziel", "izolacj", "odseparow"],
             ]),
             solution=(
                 "Sekret nie jest chroniony sam z siebie: jest zasobem, a prawa wynikają z "
                 "UPRAWNIEŃ. Domyślnie treść jest tylko zakodowana, nie SZYFROWANA, więc "
                 "odczyt zasobu = odczyt sekretu dla każdego z prawem GET/LIST. Groźniejsze: kto "
                 "może TWORZYĆ zasoby w przestrzeni nazw, ten może uruchomić WŁASNY OBRAZ i "
                 "zamontować cudzy sekret — czyli pośrednio go odczytać, nawet bez prawa "
                 "podglądu. Model ochrony: (1) RBAC zawężone do konkretnych nazw sekretów, a nie "
                 "całej przestrzeni; (2) SZYFROWANIE W SPOCZYNKU z kluczem w zewnętrznym "
                 "magazynie; (3) ROZDZIELENIE przestrzeni nazw i zespołów, żeby zakres praw był "
                 "mały; (4) lepsze podejście: nie montować sekretów wcale, tylko pobierać je z "
                 "zewnętrznego magazynu tożsamością zasobu. Granica: samo „używanie sekretów” "
                 "bez kontroli nad tym, kto tworzy zasoby, jest iluzją — ostateczną granicą jest "
                 "uprawnienie do uruchamiania kodu."
             ),
             expect="""RBAC i brak szyfrowania domyślnie; tworzenie zasobów = odczyt pośredni; szyfrowanie, izolacja, magazyn zewnętrzny.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: get, list, wyświetl, wyświetlenie, podgląd, podglad, nie szyfruje, base64.""")
]


def fill() -> None:
    register(_T)
