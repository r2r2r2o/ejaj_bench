# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wcf-h-serializacja-typy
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
"""wcf-h-serializacja-typy — WCF: pole w odpowiedzi jest puste mimo ustawionej wartości

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wcf-h-serializacja-typy", domain="wcf", level=4,
             tags=["edge", "statyczna"],
             title="WCF: pole w odpowiedzi jest puste mimo ustawionej wartości",
             prompt=(
                 "Serwer zwraca obiekt z wypełnionymi danymi, ale u klienta część pól jest pusta. "
                 "Wyjaśnij, co decyduje o tym, które pola przechodzą przez granicę, i jak to "
                 "naprawić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["serializacj", "serializowan", "szeregowanie", "kontrakt danych", "atrybut"],
                 ["prywatn", "publiczn", "pole", "właściwośc", "wlasciwosc", "getter", "setter", "dostęp", "dostep"],
                 ["oznacz", "oznaczen", "adnotacj", "atrybut", "deklaracj", "konfiguracj"],
                 ["domyśln", "domysln", "null", "pominięt", "pominiety", "ignorowan"],
             ]),
             solution=(
                 "Przez granicę przechodzi tylko to, co SERIALIZATOR uzna za część KONTRAKTU "
                 "DANYCH: zależą od tego OZNACZENIA/ATRYBUTY, widoczność członków (POLA "
                 "PRYWATNE i WŁAŚCIWOŚCI bez odpowiednich akcesorów wypadają), a także "
                 "KONFIGURACJA samego serializatora (tryb opt-in kontra opt-out). Dlatego obiekt "
                 "może mieć wartość u nadawcy, a u odbiorcy puste pole — nie ma błędu, jest "
                 "tylko POMINIĘTY element. Kwalifikacja: przy kontrakcie OZNACZENIOWYM "
                 "jawnie OZNACZONY (ADNOTACJA, ATRYBUT, DEKLARACJA) członek PRYWATNY też się "
                 "serializuje — pole przechodzi, bo je OZNACZONO, nie dlatego że jest publiczne. "
                 "Naprawa: jawnie OZNACZYĆ członki, które mają być przesyłane, użyć WŁAŚCIWOŚCI "
                 "z publicznym GETTEREM i SETTEREM, sprawdzić ustawienia serializacji "
                 "(kolejność, tryb, nazwy elementów) i czy nie wykluczono pola (IGNOROWANE). "
                 "Diagnostyka: przechwycić surowy komunikat i zobaczyć, czy pole w ogóle jest "
                 "w XML/JSON — to od razu rozstrzyga, czy problem jest w umowie, czy w logice. "
                 "Wartości DOMYŚLNE i NULL bywają dodatkowo pomijane w komunikacie (DOMYŚLNIE "
                 "POMINIĘTE), więc odbiorca powinien mieć zdefiniowane zachowanie dla braku "
                 "pola. DOSTĘP (dostępność) członka to warunek domyślny, nie reguła absolutna."
             ),
             expect="""Serializator wysyła tylko oznaczone publiczne członki; sprawdzić atrybuty, właściwości i surowy komunikat.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: domyśln, domysln, null, pominięt, pominiety, ignorowan.""")
]


def fill() -> None:
    register(_T)
