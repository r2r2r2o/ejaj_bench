# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dane-anomalia-rachunek
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""dane-anomalia-rachunek — Wykrywanie anomalii: który wiersz jest podejrzany

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="dane-anomalia-rachunek", domain="anomalie", level=3,
             title="Wykrywanie anomalii: który wiersz jest podejrzany",
             prompt=("Cztery transakcje tego samego klienta: 12,40 zł o 09:12; 11,80 zł o 09:47; "
                     "13,10 zł o 10:05; 1240,00 zł o 10:09. Wskaż podejrzaną operację i policz, "
                     "ile razy jej kwota odbiega od typowej. Nazwij kategorię zjawiska i opisz "
                     "procedurę, którą należy zastosować, zanim operacja zostanie wstrzymana."),
             max_tokens=450,
             evaluator=must_have([
                 # kwota jest w treści — wymagamy POLICZONEJ krotności, nie przepisania liczby
                 [["100", "sto razy", "stokrotn", "100-krotn", "dwa rzędy", "dwa rzędy wielkości"]],
                 [["odstaj", "outlier", "nietypow", "anomal", "skok", "punktow"]],
                 # warstwa procesowa: nie wystarczy "blokada"
                 [["potwierdzen", "weryfikacj", "kontakt", "zadzwon", "zadzwoń", "autoryzacj",
                   "2fa", "call back", "callback"]],
                 [["fałszyw", "falszyw", "może być legaln", "moze byc legaln", "duża płatność",
                   "duza platnosc", "nie blokuj", "najpierw sprawdz"]],
             ]),
             expect="Anomalia: 1240,00 zł o 10:09 — kwota ok. 100× większa od pozostałych trzech "
                    "i pojawia się 4 minuty po poprzedniej transakcji. Typ: anomalia punktowa "
                    "(odstająca wartość). Przed blokadą: weryfikacja u klienta (2FA, telefon), "
                    "sprawdzenie historii i odbiorcy — mogła to być legalna duża płatność.",
             solution='Podejrzana jest 1240,00 zł — pozostałe mieszczą się w 11–13 zł, więc kwota jest około 100 razy większa (sto razy, dwa rzędy wielkości). To anomalia PUNKTOWA (outlier), dodatkowo 4 minuty po poprzedniej operacji. Zanim wstrzymasz: potwierdzenie u klienta (2FA/telefon), sprawdzenie historii i odbiorcy — bo to MOŻE BYĆ LEGALNA DUŻA PŁATNOŚĆ, a przedwczesna blokada da FAŁSZYWY ALARM.')
]


def fill() -> None:
    register(_T)
