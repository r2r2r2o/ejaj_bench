# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=msbuild-u-wersje-narzedzi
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
"""msbuild-u-wersje-narzedzi — MSBuild: budowanie zależy od tego, kto je uruchamia

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="msbuild-u-wersje-narzedzi", domain="msbuild", level=6,
             tags=["statyczna"],
             title="MSBuild: budowanie zależy od tego, kto je uruchamia",
             prompt=(
                 "Ten sam projekt buduje się u jednych, a u innych nie; różnice wynikają z "
                 "zainstalowanych narzędzi i zmiennych środowiska. Opisz, jak uczynić budowanie "
                 "powtarzalnym, i gdzie są jego granice."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wersj", "przypięt", "przypiet", "zablokowan", "konkretn", "pin", "dokładnie"],
                 ["środowisk", "srodowisk", "zmiennych", "maszyn", "niezależn", "niezalezn", "izolacj", "kontener"],
                 ["przywracan", "restore", "pobierz", "pakiety", "zależnośc", "zaleznos", "cache", "bufor"],
                 ["wykrywan", "sprawdz", "walidacj", "wersji", "zgodnośc", "zgodnosc", "start", "wymagania"],
                 ["granic", "nie da się", "nie da sie", "zewnętrzn", "zewnetrzn", "system", "sprzęt", "sprzet"],
             ]),
             solution=(
                 "Powtarzalność budowania wymaga trzech rzeczy: (1) PRZYPIĘTYCH WERSJI "
                 "narzędzi i pakietów — kompilator, zestaw narzędzi, pakiety w dokładnie "
                 "określonych wersjach, z PRZYWRACANIEM zależności z blokadą (lock); (2) "
                 "IZOLACJI ŚRODOWISKA — budowanie w KONTENERZE albo maszynie z przygotowanym "
                 "obrazem, żeby nie zależało od tego, co kto ma zainstalowane i jakie ma "
                 "ZMIENNE; (3) WALIDACJI na starcie — sprawdzenie WERSJI i wymagań, żeby "
                 "niezgodność była głośnym błędem, a nie tajemniczym komunikatem w połowie. "
                 "Budowanie powinno przechodzić w CZYSTYM katalogu z CACHE zależności, a nie z "
                 "pozostałości po poprzednim. Granice: nie da się w pełni odizolować od SYSTEMU "
                 "i SPRZĘTU — inne ścieżki, inne zachowanie systemu plików, inne biblioteki "
                 "systemowe; dlatego mówi się o powtarzalności w obrębie tego samego środowiska "
                 "docelowego, a nie absolutnej."
             ),
             expect="""Przypięte wersje i blokada pakietów, izolacja w kontenerze, walidacja na starcie; granice to system i sprzęt.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: przywracan, restore, pobierz, pakiety, zależnośc, zaleznos, cache, bufor.""")
]


def fill() -> None:
    register(_T)
