"""prawd-u-ruina-gracza — Prawdopodobieństwo: ruina gracza z niesprawiedliwą monetą (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prawd-u-ruina-gracza", domain="prawdopodobienstwo", difficulty=5,
             tags=["edge"],
             title="Prawdopodobieństwo: ruina gracza z niesprawiedliwą monetą (U)",
             prompt=(
                 "Gracz zaczyna z 10 zł i gra niezależnymi rundami do momentu, gdy jego "
                 "kapitał osiągnie 20 zł (górna bariera — stan końcowy, nie zysk netto) "
                 "albo spadnie do 0. W każdej rundzie wygrywa 1 zł z prawdopodobieństwem "
                 "0,45 albo przegrywa 1 zł z prawdopodobieństwem 0,55. Naiwna odpowiedź "
                 "„50%, bo stawka jest symetryczna” jest błędna. Podaj prawdopodobieństwo "
                 "wygranej i wyjaśnij, dlaczego wynik jest wrażliwy na wysokość kapitału "
                 "startowego."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["q/p", "0,55/0,45", "0,45/0,55", "1,22", "1.22", "(q/p)"],
                 ["potęg", "poteg", "wykładnicz", "wykladnicz", "1,222^", "do potęgi",
                  "rekurencj", "rekurenc", "równaniu różnicowym", "rownaniu roznicowym"],
                 # F0428: 0,1185 → 11,9% (12% w całości), nie 11%.
                 ["0,118", "0,12", "11,8%", "11.8%", "11,9%", "11.9%", "≈12", "12%",
                  "około 12", "okolo 12", "0,1185"],
                 ["kapitału startow", "kapitalu startow", "bufor", "rezerwa", "startowej kwoty"],
                 ["ruin", "błądzeni", "bladzeni", "pochłaniaj", "pochlaniaj", "absorb"],
             ]),
             solution=(
                 "To błądzenie losowe z pochłaniającymi BARIERAMI (0 i 20): klasyczny problem "
                 "RUINY gracza. Dla prawdopodobieństwa wygranej `p = 0,45` i przegranej "
                 "`q = 0,55` wzór to `P = (1 − (q/p)^i) / (1 − (q/p)^N)`, gdzie `i = 10` to "
                 "KAPITAŁ startowy, a `N = 20` cel. Stosunek `q/p = 0,55/0,45 ≈ 1,222`, więc "
                 "`P = (1 − 1,222^10) / (1 − 1,222^20) ≈ (1 − 7,44) / (1 − 55,4) ≈ 0,1185`, "
                 "czyli około **12%** (11,9%), a nie 50%. Widać POTĘGĘ (mnożnik rośnie "
                 "WYKŁADNICZO z liczbą "
                 "kroków): przewaga kasyna kumuluje się, dlatego wynik jest tak wrażliwy na "
                 "wysokość KAPITAŁU startowego — z 10 zł gracz ma mały BUFOR i wypada szybko, "
                 "a przy większym kapitale względem celu szansa rośnie. Prawdopodobieństwo "
                 "przegranej to 88%; bariery są ABSORBUJĄCE (gra się kończy), więc nie da się "
                 "„odkuć” po spadku do zera."
             ),
             expect="P ≈ 12% (0,1185) ze wzoru ruiny gracza (q/p = 0,55/0,45) przy barierach "
                    "0 i 20; przewaga rośnie wykładniczo, więc wynik zależy od kapitału "
                    "startowego; bariery pochłaniające.")
]


def fill() -> None:
    register(_T)
