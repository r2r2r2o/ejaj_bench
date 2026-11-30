# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-h-tablica-mieszajaca-pamiec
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
"""alg-h-tablica-mieszajaca-pamiec — Algorytmy: tablica mieszająca zajmuje więcej, niż powinna

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="alg-h-tablica-mieszajaca-pamiec", domain="algorytmy", level=4,
             tags=["edge", "statyczna"],
             title="Algorytmy: tablica mieszająca zajmuje więcej, niż powinna",
             prompt=(
                 "Tablica mieszająca z 50 mln wpisów zajmuje w pamięci trzy razy więcej, niż "
                 "wynika z rozmiaru samych kluczy i wartości. Wyjaśnij, gdzie ginie pamięć "
                 "i jak zmniejszyć narzut, nie tracąc stałego czasu dostępu."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["współczynnik", "wspolczynnik", "load factor", "obłożen", "oblozen"],
                 ["wskaźnik", "wskaznik", "pointer", "referencj", "obiekt"],
                 ["kubełek", "kubelek", "bucket", "łańcuch", "lancuch", "lista"],
                 ["otwarte adresowanie", "adresowani", "open addressing", "sondowan"],
             ]),
             solution=(
                 "Pamięć ginie na NARZUT STRUKTURY. Po pierwsze KAŻDY WPIS to osobny OBIEKT "
                 "alokowany na stercie, a wraz z nim WSKAŹNIK do następnego elementu w ŁAŃCUCHU "
                 "i nagłówek obiektu — razem często więcej niż same dane. Po drugie tablica "
                 "KUBEŁKÓW bywa rozmiaru 2× liczby wpisów (WSPÓŁCZYNNIK OBNOŻENIA ok. 0,5), "
                 "więc pusta połowa też zajmuje miejsce. Naprawa: OTWARTE ADRESOWANIE (wpisy "
                 "w jednej zwartej tablicy, bez wskaźników), klucze i wartości w osobnych, "
                 "zwartych tablicach typów prostych oraz współczynnik obłożenia bliżej 0,7 "
                 "zamiast 0,5."
             ),
             expect="""Narzut na wpis (wskaźnik, nagłówek), nadmiarowe kubełki; otwarte adresowanie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: współczynnik, wspolczynnik, load factor, obłożen, oblozen, kubełek, kubelek, bucket, łańcuch, lancuch, lista.""")
]


def fill() -> None:
    register(_T)
