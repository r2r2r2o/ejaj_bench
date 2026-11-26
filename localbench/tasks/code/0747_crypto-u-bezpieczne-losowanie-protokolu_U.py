"""crypto-u-bezpieczne-losowanie-protokolu — Kryptografia: protokół zbudowany z poprawnych elementów nadal jest łamany

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="crypto-u-bezpieczne-losowanie-protokolu", domain="kryptografia", difficulty=5,
             title="Kryptografia: protokół zbudowany z poprawnych elementów nadal jest łamany",
             prompt=(
                 "Protokół używa sprawdzonych szyfrów, podpisów i losowych wartości, a mimo to "
                 "poddaje się atakowi powtórzenia. Opisz, czego brakuje w projekcie, i jak "
                 "projektować wymianę komunikatów odporną na odtwarzanie."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["świeżoś", "swiezos", "powtórzen", "powtorzen", "replay", "odtworzen", "ponowne wysłanie"],
                 ["nonce", "licznik", "numer sekwencyjny", "znacznik czasu", "unikaln", "jednoraz"],
                 ["sesj", "identyfikator sesji", "kontekst", "związan", "zwiazan", "przypisan"],
                 ["okno", "ważnoś", "waznos", "termin", "odrzuc", "odrzucenie", "już widzian", "juz widzian", "historia"],
                 ["kolejnoś", "kolejnos", "numer", "sekwencj", "wykryj powtórzen", "wykryj powtorzen"],
             ]),
             solution=(
                 "Poprawne elementy nie składają się same w bezpieczny protokół — brakuje "
                 "ŚWIEŻOŚCI. Bez niej poprawnie podpisany komunikat można przechwycić i wysłać "
                 "POWTÓRNIE (replay), a serwer wykona operację drugi raz, bo podpis i szyfr są "
                 "nadal ważne. Środki: (1) NONCE albo LICZNIK jednorazowy w każdym komunikacie, "
                 "powiązany z SESJĄ; (2) wykrywanie POWTÓRZEŃ przez historię widzianych "
                 "wartości albo monotoniczny NUMER SEKWENCYJNY, a w rozproszeniu — współdzielony "
                 "licznik; (3) znacznik czasu z wąskim OKNEM WAŻNOŚCI, jako uzupełnienie, nie "
                 "zamiast licznika, bo zegary się rozjeżdżają; (4) związanie komunikatu z "
                 "KONTEKSTEM sesji (identyfikator, role), żeby nie dało się przenieść go do "
                 "innej sesji. Zasada nadrzędna: nie wymyślać protokołu — używać gotowych "
                 "(TLS, mechanizmów standardowych), a jeśli już, to z dowodem i przeglądem."
             ),
             expect="Brak świeżości; nonce/licznik, wykrywanie powtórzeń, okno ważności i związanie z sesją.")
]


def fill() -> None:
    register(_T)
