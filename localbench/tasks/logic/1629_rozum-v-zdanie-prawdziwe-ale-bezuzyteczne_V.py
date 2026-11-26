"""rozum-v-zdanie-prawdziwe-ale-bezuzyteczne — Rozumowanie: prawdziwe zdanie, z którego nic nie wynika (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rozum-v-zdanie-prawdziwe-ale-bezuzyteczne", domain="rozumowanie",
             difficulty=4,
             title="Rozumowanie: prawdziwe zdanie, z którego nic nie wynika (V)",
             prompt=(
                 "Firma ogłasza: „90% naszych klientów poleca nas znajomym”. Ankieta została "
                 "rozdana na konferencji branżowej uczestnikom, którzy wypełnili ją w zamian za "
                 "bon do kawiarni; odpowiedziało 120 z 4000 klientów.\n\n"
                 "Zdanie jest prawdziwe. Wyjaśnij, dlaczego nie mówi nic o ogóle klientów, "
                 "i wskaż dwa różne mechanizmy zaburzające wynik."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["próba", "proba", "próbk", "probk", "reprezentatyw"],
                 ["samowyb", "samo-wyb", "zgłosili się", "zglosili sie", "kto chciał", "kto chcial",
                  "nie losow", "ochotnicz"],
                 ["konferencj", "uczestnic", "branżow", "branzow", "środowisk", "srodowisk"],
                 ["3%", "120", "4 000", "4000", "niewielk", "mała część", "mala czesc", "niski odsetek",
                  "niska stop"],
                 ["systematyczn", "obciąż", "obciaz", "stronnicz", "nie jest reprezentatywn"],
             ]),
             solution=(
                 "Zdanie jest prawdziwe o tych, którzy odpowiedzieli — i tylko o nich. Problem "
                 "jest w doborze PRÓBY, a nie w arytmetyce: 120 z 4000 to 3%, więc nawet gdyby "
                 "wszystko było w porządku, przedział ufności byłby szeroki, a wynik obciążony. "
                 "Dwa niezależne mechanizmy: (1) SAMOWYBÓR (błąd ochotniczy) — ankietę "
                 "wypełniają ci, którzy mają silniejszą opinię, zwykle skrajną, a zadowoleni "
                 "z biegłym kontaktem klienci po prostu ignorują formularz; (2) dobór ŚRODOWISKOWY "
                 "— respondenci to UCZESTNICY KONFERENCJI BRANŻOWEJ, czyli ludzie zawodowo "
                 "zainteresowani tematem i mocniej zaangażowani w produkt, a nie typowi klienci "
                 "reprezentatywni dla całej bazy. Bon do kawiarni dokłada trzeci mechanizm: "
                 "zachęta przyciąga osoby, które wypełnią ankietę dla nagrody, bez względu na "
                 "opinię. Skutek jest SYSTEMATYCZNY, nie losowy — dlatego nie da się go "
                 "„poprawić” zwiększeniem liczby odpowiedzi: więcej osób z tego samego grona "
                 "wzmacnia obciążenie zamiast je zmniejszać. Zdanie „90% klientów poleca” jest "
                 "więc nadużyciem: poprawna wersja brzmi „90% z 120 uczestników konferencji, "
                 "którzy wypełnili ankietę”."
             ),
             expect="Próba nie jest reprezentatywna: samowybór + środowisko konferencyjne; 3% "
                    "odpowiedzi, obciążenie systematyczne.")
]


def fill() -> None:
    register(_T)
