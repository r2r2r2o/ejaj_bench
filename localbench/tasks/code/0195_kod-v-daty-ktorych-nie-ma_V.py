# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kod-v-daty-ktorych-nie-ma
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""kod-v-daty-ktorych-nie-ma — Kod: harmonogram gubi zadania raz w roku (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kod-v-daty-ktorych-nie-ma", domain="kod",
             level=5,
             title="Kod: harmonogram gubi zadania raz w roku (V)",
             prompt=(
                 "Zadanie cykliczne ma się wykonywać codziennie o 02:30 czasu lokalnego. "
                 "Harmonogram jest generowany raz na kwartał, jako lista dat w UTC, i zapisywany "
                 "do bazy. Raz w roku niektóre zadania nie wykonują się wcale, a raz w roku "
                 "wykonują się dwa razy. Logi nie pokazują błędu. Wyjaśnij, co się dzieje."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["czas letni", "czasu letniego", "letni", "zimowy"],
                 ["przesunięcie zegar", "przesuniecie zegar", "przeskok", "przeskakuje",
                  "przesuwa zegar"],
                 ["nie istnieje", "nie ma takiej", "nie wystąpi", "nie występuje", "nie wystepuje",
                  "wiosn"],
                 ["dwukrotnie", "powtarza się", "powtarza sie", "duplikat", "drugie wykonanie"],
                 ["timezone", "stre", "zoneinfo", "iana", "reguł"],
             ]),
             solution=(
                 "Winny jest CZAS LETNI i to, że harmonogram liczy daty z góry, w UTC, na cały "
                 "kwartał. Przy przejściu na CZAS LETNI zegar przeskakuje z 02:00 na 03:00, "
                 "więc godzina 02:30 po prostu NIE ISTNIEJE tej nocy — żaden moment lokalny jej "
                 "nie odpowiada i zadanie zaplanowane na tę datę wypada z listy. Przy powrocie "
                 "na CZAS ZIMOWY zegar cofa się z 03:00 na 02:00, więc 02:30 występuje DWA RAZY "
                 "i jeśli daty są liczone jako kolejne wartości UTC, zadanie odpala DWUKROTNIE — "
                 "stąd podwójne wykonanie i brak jakiegokolwiek błędu w logach, bo z punktu "
                 "widzenia systemu wszystko jest poprawne. Do tego dochodzi to, że harmonogram "
                 "jest generowany na KWARTAŁ z góry: reguły zmiany czasu na kolejny kwartał "
                 "mogą się zmienić (rządy modyfikują je z kilkumiesięcznym wyprzedzeniem), a "
                 "przeliczone już daty UTC zostają w bazie i nie reagują. Poprawne podejście: "
                 "przechowywać regułę („codziennie 02:30 w strefie Europe/Warsaw”), a nie "
                 "wyliczone daty, i przeliczać przy każdym uruchomieniu z aktualnej bazy stref "
                 "IANA (zoneinfo, strefa z bazy zamiast stałego offsetu). Godzinę 02:30 trzeba "
                 "dodatkowo zdefiniować jawnie: „pierwsze wystąpienie” albo „przesunąć na 03:00, "
                 "gdy nie istnieje”. Bez tej decyzji każda implementacja jest tylko pozornie "
                 "poprawna."
             ),
             expect="""Zmiana czasu: 02:30 nie istnieje przy przejściu na letni, występuje dwa razy przy powrocie; trzymać regułę w strefie, nie daty UTC.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: przesunięcie zegar, przesuniecie zegar, przeskok, przeskakuje, przesuwa zegar, dwukrotnie, powtarza się, powtarza sie, duplikat, drugie wykonanie.""")
]


def fill() -> None:
    register(_T)
