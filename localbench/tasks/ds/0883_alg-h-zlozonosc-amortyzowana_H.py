# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-h-zlozonosc-amortyzowana
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""alg-h-zlozonosc-amortyzowana — Algorytmy: złożoność amortyzowana (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='alg-h-zlozonosc-amortyzowana', domain='algorytmy', level=4, tags=["edge"],
             title='Algorytmy: złożoność amortyzowana (H)',
             prompt='Operacja append na liście dynamicznej raz kosztuje O(n), a raz O(1). Dlaczego mówi się, że koszt amortyzowany to O(1), i kiedy to przestaje być prawdą?',
             max_tokens=900,
             evaluator=must_have([
                 ['suma kosztów', 'suma kosztow', 'łączny koszt', 'laczny koszt'],
                 ['podwojen', 'dwukrotn', 'rozszerz', 'rozszerzen'],
                 ['gwarantowanym czasie', 'gwarantowany czas', 'skok', 'czasie rzeczywistym'],
                 ['rzadk', 'rzadko', 'pamięc', 'pamiec', 'wstawianie w środek', 'wstawianie w srodek'],
             ]),
             solution='Lista dynamiczna przy braku miejsca alokuje nowy, większy bufor (typowo PODWOJENIE) i przepisuje wszystkie elementy — pojedyncza operacja kosztuje wtedy O(n). Ale takie przepisanie zdarza się RZADKO: po n operacjach łączny koszt przepisywania to 1 + 2 + 4 + … + n < 2n, więc średnio na operację przypada O(1) — i to jest koszt AMORTYZOWANY. To nie to samo co najgorszy przypadek: pojedyncza operacja nadal może kosztować O(n), co ma znaczenie w systemach czasu rzeczywistego (tam taki „skok” jest niedopuszczalny — używa się wtedy struktury o gwarantowanym czasie, np. listy powiązanej z pulą węzłów albo bufora o stałym rozmiarze). Przestaje być prawdą przy operacjach WSTAWIANIA W ŚRODEK (O(n) zawsze, bo trzeba przesunąć resztę) oraz gdy pamięć jest ograniczona i alokacja nowego bufora zawodzi — wtedy „amortyzacja” nie ma z czego oddać.',
             expect="""Amortyzowany O(1), bo podwojenia zdarzają się rzadko (suma kosztów < 2n). Najgorszy przypadek to nadal O(n); nie dotyczy to wstawiania w środek, które jest O(n) zawsze.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: gwarantowanym czasie, gwarantowany czas, skok, czasie rzeczywistym.""")
]


def fill() -> None:
    register(_T)
