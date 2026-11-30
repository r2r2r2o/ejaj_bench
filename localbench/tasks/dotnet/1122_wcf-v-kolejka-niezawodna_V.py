# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wcf-v-kolejka-niezawodna
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""wcf-v-kolejka-niezawodna — WCF: komunikat zginął przy chwilowym braku sieci

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wcf-v-kolejka-niezawodna", domain="wcf", level=5,
             tags=["statyczna"],
             title="WCF: komunikat zginął przy chwilowym braku sieci",
             prompt=(
                 "Podczas krótkiej awarii sieci jeden komunikat nie dotarł, a nadawca nie "
                 "zauważył problemu. Wyjaśnij, jakie zachowanie trzeba włączyć i czym się za to "
                 "płaci."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["kolejk", "bufor", "kolejkowan", "przechowywan", "ponown"],
                 ["potwierdzen", "potwierdz", "dostarczen", "ack", "gwarancj"],
                 ["duplikat", "powtórzen", "powtorzen", "dwa razy", "idempotentn", "klucz"],
                 ["koszt", "narzut", "opóźnien", "opoznien", "wydajnośc", "wydajnosc", "złożonośc", "zlozonosc"],
             ]),
             solution=(
                 "Niezawodność zależy od mechanizmu — trzeba włączyć trwałe KOLEJKOWANIE "
                 "(KOLEJKA, BUFOR): nadawca zapisuje komunikaty lokalnie i PONAWIA DOSTARCZENIE "
                 "(PONOWNIE), aż odbierze POTWIERDZENIE (ACK, POTWIERDZONE DOSTARCZENIE), "
                 "a warstwa pośrednia je PRZECHOWUJE — z WYGAŚNIĘCIEM (timeout komunikatu) "
                 "i kolejką dead-letter dla tych, których nie dało się doręczyć. To daje "
                 "GWARANCJĘ dostarczenia przynajmniej raz, ale otwiera problem DUPLIKATÓW "
                 "(DWA RAZY ten sam komunikat) — dlatego odbiorca musi być IDEMPOTENTNY albo "
                 "odrzucać POWTÓRZENIA po KLUCZU operacji. Kwalifikacja: POTWIERDZENIE "
                 "KOLEJKI to nie dowód przetworzenia biznesowego — mówi tylko, że komunikat "
                 "nie zginął w transporcie; „niezawodność” liczy się do granicy mechanizmu, "
                 "nie dalej. Cena: większy NARZUT (KOSZT zapisu lokalnego, potwierdzenia, "
                 "większe komunikaty), rosnące OPÓŹNIENIE (komunikat leci dopiero, gdy jest "
                 "kanał), wyższa ZŁOŻONOŚĆ i spadek WYDAJNOŚCI. Wniosek: niezawodność "
                 "kupuje się kosztem szybkości i prostoty, więc włącza się ją tam, gdzie utrata "
                 "komunikatu jest naprawdę niedopuszczalna."
             ),
             expect="Kolejkowanie z ponawianiem i potwierdzeniem, idempotencja po kluczu; koszt to narzut, opóźnienie i złożoność.")
]


def fill() -> None:
    register(_T)
