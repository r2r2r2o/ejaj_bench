# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=android-u-baza-offline-sync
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
"""android-u-baza-offline-sync — Android: synchronizacja offline bez konfliktów

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-u-baza-offline-sync", domain="android", level=6,
             tags=["statyczna"],
             title="Android: synchronizacja offline bez konfliktów",
             prompt=(
                 "Aplikacja działa offline i synchronizuje dane po powrocie sieci. Opisz, jak "
                 "uniknąć nadpisania cudzych zmian, jak rozpoznać duplikaty i jak rozwiązać konflikt. "
                 "Podaj nazwy technik."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wersj", "version", "rewizj", "revision", "etag", "updated_at"],
                 ["idempot", "idempotentn", "klucz idempotentn", "client id", "uuid"],
                 ["konflikt", "conflict", "kolizj"],
                 ["last write", "ostatni zapis", "wektor", "vector clock", "scalanie", "scal", "merge", "ręczn", "reczn", "użytkownik", "uzytkownik"],
             ]),
             solution=(
                 "Trzy filary. (1) WERSJONOWANIE: każdy rekord ma WERSJĘ/ETAG; zapis z nieaktualną "
                 "wersją jest odrzucany, więc nie nadpisujemy cudzych zmian po cichu. (2) "
                 "IDEMPOTENCJA: operacje mają KLUCZ IDEMPOTENTNY (UUID nadany na kliencie), więc "
                 "ponowna wysyłka po zerwaniu sieci nie tworzy DUPLIKATÓW. (3) ROZWIĄZANIE "
                 "KONFLIKTÓW: jawna strategia — LAST WRITE WINS wg znacznika czasu, WEKTORY "
                 "ZEGAROWE do wykrycia równoległych zmian albo scalanie po polach. Zmiany czekają "
                 "lokalnie w KOLEJCE/OUTBOX i są wypychane w kolejności."
             ),
             expect="""Wersje/ETag, klucze idempotentne, jawne rozwiązywanie konfliktów, outbox.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: last write, ostatni zapis, wektor, vector clock, scalanie, scal, merge, ręczn, reczn, użytkownik, uzytkownik.""")
]


def fill() -> None:
    register(_T)
