"""llm-v-vram-budzet — LLM: budżet pamięci karty

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="llm-v-vram-budzet", domain="llm", difficulty=4,
             title="LLM: budżet pamięci karty",
             prompt=(
                 "Model ma 7 mld parametrów zapisanych w 4 bitach, okno 32 tys. tokenów i równoległe "
                 "przetwarzanie 8 sekwencji. Oszacuj, co zajmuje pamięć karty i gdzie jest granica."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["wagi", "3.5 gb", "3,5 gb", "4 gb"],
                 ["kv cache", "cache kluczy"],
                 ["n_kv_heads", "gqa", "głow", "warstw"],
                 ["aktywacj", "fragmentacj", "rezerw"],
                 ["rośnie liniowo", "liniow", "kwadratow", "skaluje"],
             ]),
             solution=(
                 "Pierwszy składnik to WAGI: 7 mld parametrów po 4 bity daje około 3.5 GB. Drugi, "
                 "zwykle większy przy długim oknie, to KV CACHE — rośnie liniowo z liczbą "
                 "przetwarzanych tokenów, liczbą WARSTW i GŁÓW KV (przy GQA głów KV jest mniej, "
                 "więc cache maleje kilkukrotnie), razy liczba sekwencji. Trzeci to AKTYWACJE i "
                 "BUFORY robocze, plus rezerwa na FRAGMENTACJĘ sterty. Granica: przy 8 sekwencjach "
                 "po 32 tys. tokenów cache potrafi przewyższyć wagi, a całkowite zużycie nie "
                 "skaluje się liniowo z liczbą parametrów."
             ),
             expect="Wagi ~3.5 GB, KV cache liniowo, aktywacje i fragmentacja.")
]


def fill() -> None:
    register(_T)
