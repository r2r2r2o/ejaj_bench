"""llm-h-kontekst-rosnacy — LLM: rosnący kontekst a koszt (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='llm-h-kontekst-rosnacy', domain='llm', difficulty=3, tags=["edge"],
             title='LLM: rosnący kontekst a koszt (H)',
             prompt='Rozmowa z asystentem po 20 turach zwalnia i drożeje, choć każda odpowiedź jest krótka. Jaki mechanizm za to odpowiada i co się zmieni po włączeniu strumieniowania?',
             max_tokens=900,
             evaluator=must_have([
                 ['kontekst', 'historia', 'cała rozmowa', 'cala rozmowa'],
                 ['przeliczan', 'liczon na nowo', 'od nowa', 'prefill'],
                 ['kv cache', 'cache', 'pamięc podręczn', 'pamiec podreczn'],
                 ['pierwsz', 'prefill', 'czas do pierwszego', 'ttft'],
             ]),
             solution='Każda tura wysyła CAŁĄ HISTORIĘ rozmowy, a model przy każdej odpowiedzi PRZELICZA cały kontekst (faza prefill). Koszt rośnie więc w przybliżeniu kwadratowo z liczbą tur: 20 tur to 20 × rosnący prefiks. Serwery oszczędzają to KV CACHE — jeśli prefiks się nie zmienił, nie liczą go ponownie — ale cache działa tylko dla IDENTYCZNEGO początku: dopisanie czegokolwiek na początku (system prompt ze zmienną datą) kasuje go w całości. Strumieniowanie NIE zmienia liczby liczonych tokenów ani kosztu — poprawia tylko CZAS DO PIERWSZEGO TOKENU (TTFT). Realne sposoby: skracanie historii (okno + streszczenie), stała treść na początku, limit max_tokens i liczenie kosztu per token wejścia i wyjścia osobno.',
             expect='Każda tura przelicza całą historię (prefill), koszt rośnie z długością kontekstu; KV cache pomaga tylko przy niezmienionym prefiksie. Strumieniowanie zmienia TTFT, nie koszt.')
]


def fill() -> None:
    register(_T)
