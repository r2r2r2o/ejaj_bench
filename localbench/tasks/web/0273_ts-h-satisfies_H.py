# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ts-h-satisfies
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
"""ts-h-satisfies — TypeScript: `satisfies` zamiast adnotacji

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ts-h-satisfies", domain="typescript", level=4, tags=["edge", "statyczna"],
             title="TypeScript: `satisfies` zamiast adnotacji",
             prompt=(
                 "Masz `const cfg = { retries: 3, mode: 'fast' }`. Chcesz, by klucze były "
                 "sprawdzone względem typu, ale typy wartości pozostały zawężone do literałów. "
                 "Napisz deklarację i wyjaśnij, czego nie da się osiągnąć samą adnotacją typu."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["satisfies", "satisfies Record", "satisfies{"],
                 ["literal", "literał", "3", "fast"],
                 ["szersz", "szerszy typ", "number", "string"],
                 ["adnotacj", "annotat", ": record", "typing"],
                 ["utrac", "gubi", "traci", "rozszerz"],
             ]),
             solution=(
                 "const cfg = { retries: 3, mode: 'fast' } as const satisfies { retries: number; mode: string };\n\n"
                 "Adnotacja `: { retries: number; mode: string }` sprawdza klucze, ale ROZSZERZA typy "
                 "wartości do szerszego `number`/`string` i traci informację, że `mode` to "
                 "dokładnie literał 'fast'. `satisfies` weryfikuje zgodność bez UTRATY zawężenia: "
                 "dzięki `as const` `cfg.mode` pozostaje literałem 'fast', a `cfg.retries` liczbą 3. Samo "
                 "`as const` nie sprawdzi zgodności z typem, a samo `satisfies` z polami `number` i "
                 "`string` nie zachowa literałów."
             ),
             expect="""satisfies zachowuje literały; adnotacja je rozszerza.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: szersz, szerszy typ, number, string.""")
]


def fill() -> None:
    register(_T)
