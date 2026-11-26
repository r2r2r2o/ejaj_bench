"""llm-rag — LLM: RAG — pipeline

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw_negacja

_T: list[Task] = [
    Task(key="llm-rag", domain="llm", difficulty=2, lang="pl", title="LLM: RAG — pipeline",
         prompt=("Opisz pipeline RAG w 4 krokach (od dokumentów do odpowiedzi) i wskaż dwa najczęstsze powody, "
                 "dla których RAG zwraca złe odpowiedzi."),
         max_tokens=500,
         # WADA #83: samo `kw()` dawało 1.0 odpowiedzi „RAG nie ma chunkingu,
         # nie używa embeddingów, halucynacje nie istnieją". Zmierzona regresja
         # z oceny zewnętrznej P0; `kw_negacja` odrzuca zaprzeczenie pojęć.
         evaluator=kw_negacja([("chunking", ["chunk", "dziel", "podział", "podzial"]),
                       ("embeddingi", ["embedding", "wektor", "embe"]),
                       ("wyszukiwanie", ["wyszuk", "retriev", "podobn", "similarity", "vektor", "faiss"]),
                       ("generowanie", ["generuj", "prompt", "kontekst", "llm odpowiad"]),
                       ("błąd1", ["chunk", "podział", "podzial", "zły retrieval", "zly retrieval", "nie trafia"]),
                       ("błąd2", ["halucyn", "brak kontekstu", "za dużo", "za duzo", "szum"])]),
         expect="Chunking → embeddingi → wyszukiwanie top-k → wstrzyknięcie kontekstu do promptu i generacja. "
                "Typowe błędy: zły podział na chunki (kontekst rozcięty) i słaby retrieval (nie trafia w potrzebny "
                "fragment), plus halucynacje gdy kontekst nie zawiera odpowiedzi.")
]


def fill() -> None:
    register(_T)
