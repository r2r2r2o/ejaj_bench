# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-u-porownanie-json
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""yaml-u-porownanie-json — YAML: zamiana na JSON i utrata informacji (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-u-porownanie-json", domain="yaml", level=6, tags=["statyczna"],
             title="YAML: zamiana na JSON i utrata informacji (ultra hard)",
             prompt=(
                 "Konwersja YAML → JSON → YAML gubi część rzeczy w konfiguracji. Wymień, co "
                 "przepada i dlaczego, oraz jak temu zaradzić."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["kotwic", "alias", "anchor", "&", "*"],
                 ["komentarz", "komentarze", "#", "comment"],
                 ["kolejno", "kolejność kluczy", "kolejnosci kluczy", "ordering", "zachowan"],
                 ["tag", "tagi", "typ niestandardow", "typ"],
                 ["wielolinijk", "styl", "blok", "|", "formatowan", "formatowanie"],
                 ["dokument", "wielu dokument", "---", "wielodokument"],
             ]),
             solution=(
                 "Przepada: KOTWICE i ALIASY (rozwiązują się do kopii — tracisz dziedziczenie), "
                 "KOMENTARZE (JSON ich nie ma), informacja o TAGACH i typach niestandardowych, "
                 "STYL zapisu (blok `|` vs złożony, wielolinijkowość) oraz podział na WIELE "
                 "DOKUMENTÓW (`---`), bo jeden plik JSON to jedna struktura. Zostaje KOLEJNOŚĆ "
                 "kluczy, ale tylko jeśli parser jej nie posortuje — w wielu narzędziach ginie i "
                 "to. Zaradzić można generując konfigurację z jednego źródła prawdy "
                 "(szablon/render) zamiast konwertować tam i z powrotem."
             ),
             expect="""Giną kotwice, komentarze, tagi, styl i podział na dokumenty; renderuj z jednego źródła.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kolejno, kolejność kluczy, kolejnosci kluczy, ordering, zachowan.""")
]


def fill() -> None:
    register(_T)
