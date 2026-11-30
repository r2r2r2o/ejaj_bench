# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-u-rag-ewaluacja
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""llm-u-rag-ewaluacja — RAG: pomiar retrievalu i generacji osobno

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="llm-u-rag-ewaluacja", domain="llm", level=6,
             title="RAG: pomiar retrievalu i generacji osobno",
             prompt=(
                 "Zespół zmienił model embeddingów w systemie RAG. Odpowiedzi stały się gorsze, "
                 "ale nikt nie wie, czy zawinił retriever, czy generator. Zaprojektuj pomiar, "
                 "który to rozdzieli, i wskaż, jakiego błędu w interpretacji uniknąć."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["recall@k", "recall", "trafność retrievalu", "hit rate"],
                 ["kontekst", "chunk", "dokument źródłow", "cytowan"],
                 ["osobno", "rozdziel", "dwa etapy", "niezależn"],
                 ["złudzenie", "pozorna poprawa", "confident", "halucynacj", "nadmierna pewno"],
                 ["zbiór testowy", "golden", "oznaczon", "adnotacj", "label"],
                 ["mr", "mean reciprocal rank", "ndcg", "ranking"],
             ]),
             solution=(
                 "Mierzymy OSOBNO dwa etapy. Retriever: RECALL@k i MRR (albo nDCG) na zbiorze "
                 "testowym z oznaczonymi dokumentami źródłowymi — czy właściwy fragment w ogóle "
                 "wchodzi do KONTEKSTU. Generator: ocena odpowiedzi przy podanym, poprawnym "
                 "kontekście (i osobno przy złym). Dopiero porównanie tych dwóch liczb mówi, gdzie "
                 "jest regresja. Pułapka interpretacyjna: model może dawać odpowiedzi o POZORNEJ "
                 "poprawie — płynniejsze, ale bez pokrycia w kontekście (nadmierna pewność, "
                 "halucynacja), jeśli mierzy się tylko płynność. Chunkowanie też trzeba trzymać "
                 "stałe, inaczej zmiana modelu embeddingów miesza się ze zmianą podziału."
             ),
             expect="""Recall@k/nDCG osobno od oceny generatora; pułapka płynności.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kontekst, chunk, dokument źródłow, cytowan, złudzenie, pozorna poprawa, confident, halucynacj, nadmierna pewno, zbiór testowy, golden, oznaczon, adnotacj, label.""")
]


def fill() -> None:
    register(_T)
