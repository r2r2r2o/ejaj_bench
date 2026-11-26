"""llm-u-rag-ewaluacja — RAG: pomiar retrievalu i generacji osobno

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="llm-u-rag-ewaluacja", domain="llm", difficulty=5,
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
             expect="Recall@k/nDCG osobno od oceny generatora; pułapka płynności.")
]


def fill() -> None:
    register(_T)
