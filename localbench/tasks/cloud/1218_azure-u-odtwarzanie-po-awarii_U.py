# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=azure-u-odtwarzanie-po-awarii
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""azure-u-odtwarzanie-po-awarii — Azure: odtwarzanie po katastrofie na papierze i w praktyce

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-u-odtwarzanie-po-awarii", domain="azure", level=6,
             tags=["statyczna"],
             title="Azure: odtwarzanie po katastrofie na papierze i w praktyce",
             prompt=(
                 "Zespół twierdzi, że ma plan odtwarzania po katastrofie. Dokument opisuje "
                 "kopie zapasowe, ale nikt nigdy niczego nie odtworzył. Wyjaśnij, jak sprawdzić "
                 "ten plan i gdzie dokument rozjedzie się z rzeczywistością."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["rto", "rpo", "cel", "czas odtworzen", "utrat", "punkt odtworzen"],
                 ["próbn", "probn", "test", "ćwiczen", "cwiczen", "gra", "game day", "regularn"],
                 ["kopi", "backup", "migawk", "snapshot", "przechowywan", "niezmienn", "wersjonowan"],
                 ["odtworzen", "restore", "przywróc", "przywroc", "czas", "godzin", "dni", "kolejnośc", "kolejnosc"],
                 ["zależnoś", "zaleznos", "kolejnoś", "kolejnosc", "kolej", "tożsamośc", "tozsamosc", "sieć", "siec", "sekret"],
             ]),
             solution=(
                 "Plan bez PRÓBY jest życzeniem. Najpierw trzeba zapisać dwa cele: RTO (jak "
                 "szybko system wstaje) i RPO (ile danych wolno utracić) — bez nich nie da się "
                 "ocenić, czy KOPIE w ogóle wystarczają. Potem ĆWICZENIE: regularne, w "
                 "wyznaczonym terminie, z ODTWORZENIEM w czystym środowisku i zmierzonym "
                 "CZASEM. Dokument rozjedzie się z rzeczywistością w czterech miejscach: (1) "
                 "KOPIE istnieją, ale restore trwa GODZINY albo DNIE, bo dane trzeba "
                 "odtworzyć w odpowiedniej KOLEJNOŚCI; (2) brakuje zależności, o których nikt "
                 "nie pomyślał — TOŻSAMOŚĆ, SIEĆ, DNS, SEKRETY i certyfikaty; (3) kopie są w "
                 "tym samym regionie co katastrofa albo są niezmienne w złym sensie i nie da "
                 "się ich wersjonować; (4) plan nie mówi, kto podejmuje decyzję i jak ogłasza "
                 "przełączenie. Wniosek: miernikiem gotowości jest udane ćwiczenie, nie liczba "
                 "stron dokumentu."
             ),
             expect="RTO/RPO, ćwiczenia z pomiarem, weryfikacja kopii i kolejności; brakuje tożsamości, sieci, sekretów.")
]


def fill() -> None:
    register(_T)
