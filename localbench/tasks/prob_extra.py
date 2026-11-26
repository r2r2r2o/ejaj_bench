"""Prawdopodobieństwo (uzupełnienie): klasyczne, warunkowe, Bayes, wartość oczekiwana, rozkłady.

Wszystkie wartości wzorcowe policzone niezależnie (Python / ułamki dokładne).
"""
from __future__ import annotations

from . import Task, register
from ._ext import has_num, kw, labeled_pair_guard, num, prob_set
from ._probability_notation import accept_latex_fraction

_T: list[Task] = []


def fill() -> None:
    register(_T)


_T += [
    Task(key="prob-sum-2-kostki", domain="prawdopodobienstwo", difficulty=1, lang="pl",
         title="Prawdopodobieństwo: suma dwóch kostek",
         prompt=("Rzucamy dwiema kostkami. Ile wynosi prawdopodobieństwo, że suma oczek wyniesie 8? "
                 "Format: `P = <liczba>` (ułamek lub liczba)."),
         max_tokens=350,
         evaluator=accept_latex_fraction(prob_set([5 / 36], ["5/36"])),
         expect="P = 5/36 ≈ 0,1389 — sprzyjające pary: (2,6), (3,5), (4,4), (5,3), (6,2)."),
    Task(key="prob-karty-as", domain="prawdopodobienstwo", difficulty=2, lang="pl",
         title="Prawdopodobieństwo: co najmniej jeden as",
         prompt=("Losujesz 2 karty z talii 52 bez zwracania. Ile wynosi prawdopodobieństwo, że masz co "
                 "najmniej jednego asa? Format: `P = <ułamek>`."),
         max_tokens=400,
         evaluator=prob_set([1 - 1128 / 1326], ["33/221"]),
         expect="P = 33/221 ≈ 0,1493 — liczone z dopełnienia: 1 − C(48,2)/C(52,2) = 1 − 1128/1326."),
    Task(key="prob-bayes-choroba", domain="prawdopodobienstwo", difficulty=3, lang="pl",
         title="Prawdopodobieństwo: twierdzenie Bayesa",
         prompt=("Choroba występuje u 1% populacji. Test wykrywa ją u 99% chorych i daje fałszywie dodatni "
                 "u 5% zdrowych. Pacjent ma wynik dodatni — jakie jest prawdopodobieństwo, że jest chory? "
                 "Format: `P(choroba|+) = <liczba lub ułamek>`."),
         max_tokens=550,
         evaluator=prob_set([1 / 6], ["1/6"]),
         expect="P = 1/6 ≈ 16,7% (0,01·0,99 / (0,01·0,99 + 0,99·0,05) = 0,0099/0,0594)."),
    Task(key="prob-urny-bayes", domain="prawdopodobienstwo", difficulty=3, lang="pl",
         title="Prawdopodobieństwo: urny i prawdopodobieństwo odwrotne",
         prompt=("Dwie urny: A (2 czerwone, 3 białe), B (4 czerwone, 1 biała). Losujesz urnę z p = 1/2, "
                 "potem jedną kulę — wypadła czerwona. Jakie jest prawdopodobieństwo, że losowałeś z urny A? "
                 "Format: `P(A|czerwona) = <liczba>`."),
         max_tokens=900,
         evaluator=prob_set([1 / 3], ["1/3"]),
         expect="P = 1/3 (P(A∩R)=0,5·0,4=0,2; P(B∩R)=0,5·0,8=0,4; 0,2/0,6)."),
    Task(key="prob-wartosc-oczekiwana", domain="prawdopodobienstwo", difficulty=2, lang="pl",
         title="Prawdopodobieństwo: wartość oczekiwana i wariancja",
         prompt=("Rzucamy sześcienną kostką. Podaj wartość oczekiwaną E(X) i wariancję Var(X). "
                 "Format: `E = X, Var = Y`."),
         max_tokens=400,
         evaluator=labeled_pair_guard(
             [(r"(?:E\s*\(\s*X\s*\)|warto[sś]c\s+oczekiwan\w*|\bE\b)", 3.5, 0.01),
              (r"(?:Var\s*\(\s*X\s*\)|wariancj\w*|\bVar\b)", 35 / 12, 0.01)],
             prob_set([3.5, 35 / 12], [None, "35/12"])),
         expect="E = 3,5 (21/6), Var = 35/12 ≈ 2,9167."),
    Task(key="prob-niezalezne-zdarzenia", domain="prawdopodobienstwo", difficulty=2, lang="pl",
         title="Prawdopodobieństwo: niezależność i P(A∪B)",
         prompt=("P(A) = 0,5, P(B) = 0,4, zdarzenia niezależne. Podaj P(A∩B) oraz P(A∪B). "
                 "Format: `P(A∩B) = X, P(A∪B) = Y`."),
         max_tokens=300,
         evaluator=labeled_pair_guard(
             [(r"P\s*\(\s*A\s*[∩∧&]\s*B\s*\)", 0.2, 0.01),
              (r"P\s*\(\s*A\s*[∪∨]\s*B\s*\)", 0.7, 0.01)],
             prob_set([0.2, 0.7])),
         expect="P(A∩B) = 0,2 (iloczyn), P(A∪B) = 0,7 (0,5+0,4−0,2)."),
    Task(key="prob-bez-zwracania", domain="prawdopodobienstwo", difficulty=2, lang="pl",
         title="Prawdopodobieństwo: losowanie bez zwracania",
         prompt=("W koszu jest 5 kul czerwonych i 3 niebieskie. Losujesz 2 kule bez zwracania. Ile wynosi "
                 "prawdopodobieństwo, że obie są czerwone? Format: `P = <ułamek>`."),
         max_tokens=700,
         evaluator=prob_set([5 / 14], ["5/14"]),
         expect="P = 5/14 (5/8 · 4/7)."),
    Task(key="prob-warunkowe-parzyste", domain="prawdopodobienstwo", difficulty=3, lang="pl", tags=["edge"],
         title="Pułapka: prawdopodobieństwo warunkowe",
         prompt=("Rzucamy dwiema kostkami. Wiesz, że suma oczek jest PARZYSTA. Ile wynosi prawdopodobieństwo, "
                 "że suma wynosi 8? Format: `P = <ułamek>`."),
         max_tokens=500,
         evaluator=prob_set([5 / 18], ["5/18"]),
         expect="P = 5/18, a nie 5/36: przy parzystej sumie mamy 18 par, z czego 5 daje 8."),
    Task(key="prob-bayes-maszyny", domain="prawdopodobienstwo", difficulty=3, lang="pl",
         title="Prawdopodobieństwo: Bayes w produkcji",
         prompt=("Maszyna A robi 60% części z 1% braków, maszyna B 40% z 5% braków. Wybrana część jest wadliwa. "
                 "Jakie jest prawdopodobieństwo, że pochodzi z maszyny B? Format: `P(B|wadliwa) = <liczba>`."),
         max_tokens=550,
         # F0426: 0,006 + 0,02 = 0,026 (nie 0,032); 0,02/0,026 = 10/13.
         evaluator=prob_set([10 / 13], ["10/13"]),
         expect="P = 10/13 ≈ 0,7692 (0,4·0,05 / (0,6·0,01 + 0,4·0,05) = 0,02/0,026)."),
    Task(key="prob-monty-hall", domain="prawdopodobienstwo", difficulty=2, lang="pl",
         title="Prawdopodobieństwo: paradoks Monty'ego Halla",
         prompt=("Monty Hall: wybierasz bramkę 1, prowadzący otwiera bramkę 3 z kozą. Jeśli zmienisz wybór, "
                 "jakie jest prawdopodobieństwo wygranej auta? Format: `P = <ułamek>`."),
         max_tokens=400,
         evaluator=prob_set([2 / 3], ["2/3"]),
         expect="P = 2/3 — prowadzący nie otwiera bramki z autem, więc zmiana podwaja szansę."),
    Task(key="prob-rozkład-dwumianowy", domain="prawdopodobienstwo", difficulty=3, lang="pl",
         title="Prawdopodobieństwo: rozkład dwumianowy",
         prompt=("Rzucasz monetą 5 razy. Ile wynosi prawdopodobieństwo dokładnie 2 orłów? "
                 "Format: `P = <liczba>`."),
         max_tokens=400,
         evaluator=prob_set([10 / 32], ["10/32", "5/16"]),
         expect="P = 10/32 = 5/16 = 0,3125 — rozkład dwumianowy: C(5,2)/2⁵."),
    Task(key="prob-rozklad-poissona", domain="prawdopodobienstwo", difficulty=3, lang="pl",
         title="Prawdopodobieństwo: rozkład Poissona",
         prompt=("Liczba zgłoszeń na minutę ma rozkład Poissona z λ = 3. Ile wynosi P(X = 2)? Podaj z "
                 "dokładnością do 3 miejsc (e ≈ 2,71828). Format: `P = <liczba>`."),
         max_tokens=350,
         evaluator=has_num(0.224, 0.002, ["poisson", "e-3", "e^-3", "e⁻³", "λ", "lambda"]),
         expect="P = e⁻³·3²/2 ≈ 0,224."),
    Task(key="prob-iloczyn-trojki", domain="prawdopodobienstwo", difficulty=2, lang="pl",
         title="Prawdopodobieństwo: trzy niezależne zdarzenia",
         prompt=("Trzy niezależne rzuty monetą. Ile wynosi prawdopodobieństwo trzech orłów pod rząd? "
                 "Format: `P = <ułamek>`."),
         max_tokens=250,
         evaluator=prob_set([0.125], ["1/8"]),
         expect="P = 1/8 (0,5³)."),
    Task(key="prob-przynajmniej-jedna-szostka", domain="prawdopodobienstwo", difficulty=2, lang="pl",
         title="Prawdopodobieństwo: co najmniej jedna szóstka",
         prompt=("Rzucasz kostką 3 razy. Ile wynosi prawdopodobieństwo, że co najmniej raz wypadnie 6? "
                 "Format: `P = <ułamek>`."),
         max_tokens=700,
         evaluator=prob_set([91 / 216], ["91/216"]),
         expect="P = 91/216 ≈ 0,4213 — z dopełnienia: 1 − (5/6)³."),
]


def _unused() -> None:  # pragma: no cover
    _ = (num, kw)
