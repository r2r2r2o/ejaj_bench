# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=soap-v-styl-kodowania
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
"""soap-v-styl-kodowania — SOAP: narzędzie innego producenta nie rozumie komunikatu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="soap-v-styl-kodowania", domain="soap", level=5,
             tags=["statyczna"],
             title="SOAP: narzędzie innego producenta nie rozumie komunikatu",
             prompt=(
                 "Dwie biblioteki wymieniają komunikaty, ale jedna odrzuca komunikaty drugiej, "
                 "choć pola się zgadzają. Wyjaśnij, co decyduje o interpretacji komunikatu i jak "
                 "uzyskać zgodność."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["styl", "document", "rpc", "kodowan", "encoded", "literal", "konwencj"],
                 ["schemat", "xsd", "opis", "kontrakt", "definicj", "deklaracj"],
                 ["przestrzeń nazw", "przestrzen nazw", "namespace", "kwalifikowan", "prefiks", "przedrostek"],
                 ["zgodnośc", "zgodnosc", "uzgodn", "dopasow", "wymus", "narzędzi", "narzedzi", "weryfikacj"],
             ]),
             solution=(
                 "Interpretacja zależy od STYLU i KONWENCJI kodowania, nie tylko od nazw pól. "
                 "Styl DOCUMENT przekazuje dane zgodnie ze SCHEMATEM, a styl RPC z KODOWANIEM "
                 "wkłada dodatkowe metadane typów do komunikatu — oba wyglądają podobnie, ale "
                 "narzędzia interpretują je inaczej, zwłaszcza przy opakowaniu w element "
                 "operacji. Drugi czynnik to PRZESTRZENIE NAZW i KWALIFIKOWANIE elementów: ta "
                 "sama nazwa w innej przestrzeni to inny element. Zgodność uzyskuje się przez "
                 "uzgodniony KONTRAKT (SCHEMAT), ten sam STYL po obu stronach i jawną "
                 "DEKLARACJĘ, które elementy są KWALIFIKOWANE. Praktyka: nie polegać na "
                 "domyślnych ustawieniach biblioteki, testować komunikaty krzyżowo między "
                 "narzędziami producentów i przechwytywać surowy XML, bo to jedyne wiarygodne "
                 "źródło prawdy."
             ),
             expect="Styl document/rpc i kodowanie literal/encoded; zgodność przez schemat, przestrzenie nazw i kwalifikowanie.")
]


def fill() -> None:
    register(_T)
