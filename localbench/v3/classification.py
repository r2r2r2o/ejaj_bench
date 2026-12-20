"""Deterministyczna klasyfikacja verifiera i grupy; bez wyników modeli."""
from __future__ import annotations
import re
from enum import Enum
from typing import Any

class VerifierKind(str, Enum):
    STRUCTURED = "structured"
    EXEC = "exec"
    RUBRIC_JUDGE = "rubric_judge"
    ABSTENTION = "abstention"
    CONSISTENCY = "consistency"


# 9 grup kompetencyjnych (8–12 wg propozycji). Min. 89 zadań/grupę,
# wyznaczone WYŁĄCZNIE z domen w rejestrze, bez wyników modeli.
CAPABILITY_GROUPS: tuple[tuple[str, frozenset[str]], ...] = (
    ("jezyk_instrukcje", frozenset({
        "polski", "angielski", "instrukcje", "llm", "filozofia", "adversarial"})),
    ("matematyka_statystyka", frozenset({
        "matematyka", "statystyka", "prawdopodobienstwo", "probabilistyka",
        "fizyka", "wektory", "macierze", "algorytmika"})),
    ("logika_rozumowanie", frozenset({
        "logika", "rozumowanie", "wnioskowanie", "wiedza", "bledy",
        "anomalie", "wzorce"})),
    ("kod_python_dane", frozenset({
        "kod", "debug", "dane", "programowanie", "python", "json", "xml",
        "csv", "ml", "olap", "hurtownia"})),
    ("kod_natywny_dotnet", frozenset({
        "c", "cpp", "java", "csharp", "windbg", "winforms", "wpf", "wcf",
        "nuget", "msbuild", "vbnet", "powershell", "kotlin", "android",
        "androidsdk"})),
    ("bazy_orm", frozenset({
        "postgres", "sqlite", "nhibernate", "orm", "entityframework"})),
    ("infra_chmura_devops", frozenset({
        "aws", "azure", "gcp", "terraform", "docker", "kubernetes", "linux",
        "bash", "git", "grpc", "soap", "webforms", "narzedzia"})),
    ("web_api_formaty", frozenset({
        "javascript", "typescript", "rest", "yaml", "regex", "powerbi",
        "logo", "web", "mvvm"})),
    ("algorytmy_struktury_krypto", frozenset({
        "algorytmy", "struktury_danych", "kryptografia"})),
)

ABSTENTION_DOMAINS = frozenset({"adversarial", "anomalie", "bledy", "wnioskowanie"})

# Te zadania nadal oceniają otwartą odpowiedź według rubryki. Dedykowany
# evaluator nie udostępnia grup słów kluczowych niezbędnych do starej heurystyki.
_TEXT_RUBRIC_KEYS = frozenset({
    'instr-u-format-liczbowy', 'instr-v-stala-dlugosc', 'json-h-null-vs-brak', 'json-v-schema-warunkowy',
    'log-dowod-wprost', 'log-obwod-bramki', 'rest-v-201-202', 'stat-odchylenie', 'yaml-v-listy-wcięcia',
    'yaml-h-norweski', 'yaml-u-merge-wielopoziomowy', 'yaml-v-wartosc-null',
    'en-h-countable', 'prob-h-moneta-pamieta-historie', 'stat-h-pvalue-to-nie-szanse',
    'en-v-inversion', 'en-h-past-perfect-vs-past', 'json-v-jcs-kanoniczny', 'logika-u-wiedza-o-wiedzy',
    'json-u-schema-rekurencja', 'json-u-liczba-a-lancuch', 'prawd-u-warunkowanie-na-niezajsciu', 'prawd-u-dwa-etapy-bez-zalozenia',
    'basic-koty-ogon', 'log-sylogizm-1', 'pl-h-strona-bierna-podmiot', 'xml-u-mieszany-model', 'xml-h-cdata-vs-escape',
    'csv-v-przecinek-w-polu', 'csv-h-bom-utf8', 'csv-h-newline-w-polu', 'csv-h-quote-escape',
    'rozum-h-ryczalt-czy-godziny',
    'en-u-cohesion-devices', 'json-v-merge-patch-tablica', 'pl-h-biernik-żywotność', 'yaml-h-wciecie-tabulatorem',
    'stat-u-wielokrotne-testowanie', 'rozum-u-trzej-swiadkowie', 'instr-v-trzy-powody-bez-cyfr',
    'basic-sortowanie', 'en-h-false-friends', 'json-v-duze-liczby', 'yaml-zakotwiczenia',
    'rozum-u-trzy-etykiety', 'xml-u-schema-a-typ', 'macierze-h-sluch-wierszy',
    'edge-sznurek',
    'json-h-duplikaty-kluczy',
    'yaml-u-wiele-dokumentow',
    'yaml-h-wielolinijkowy-tekst', 'rozum-u-paradoks-ktory-nie-jest-paradoksem', 'pl-u-imieslow-bierny',
    'mat-h-spread-walutowy', 'prawd-h-niezalezne-nie-rozaczne',
    'logika-u-kwantyfikatory', 'prawd-h-sito-paradoks',
    'mac-u-idempotentna-i-rzut', 'prawd-v-pierwsza-szostka',
    'mac-u-macierz-odwrotna-nie-istnieje', 'mac-h-wyznacznik-sumy-nie-jest-suma',
    'logo-v-repcount',
    'rx-h-kotwica-wielolinijkowa',
})

# Kontrakt v3 jest publiczny (runspec), a kształt to dana deklaratywna (B20).
# Przeprojektowanie core-v1 przepisało `expect` tych zadań, przez co heurystyka
# zmieniała opublikowany kształt; przypinamy wartość z nagłówka TASK-SPEC-V3.
# Z tego samego powodu `instr-u-kazde-zdanie-inne`, `rozum-pulapka-wiek`
# i `stat-pulapka-ekstrapolacja` nie należą do `_TEXT_RUBRIC_KEYS` (były consistency).
_KSZTALT_Z_KONTRAKTU = {
    'prawd-u-dwa-etapy-bez-zalozenia': 'tekst',
    'prawd-u-warunkowanie-na-niezajsciu': 'wielopolowe',
    'u-top-urodziny-23': 'wielopolowe',
    'wniosk-u-zdanie-i-jego-negacja': 'tekst',
    'wniosk-v-regula-a-wyjatek': 'tekst',
    'yaml-u-merge-wielopoziomowy': 'tekst',
    'yaml-v-wartosc-null': 'wielopolowe',
}

# Po ręcznym osądzeniu promptu i wzorca: te zadania mają rozstrzygalne,
# merytoryczne odpowiedzi; samo wystąpienie frazy „nie da się” lub domena
# adversarial nie oznaczają braku odpowiedzi. Reszta nadal niezweryfikowana.
ANSWERABLE_REVIEWED = frozenset({
    "wiedza-u-fizyka-szacowanie", "prog-h-lock-po-await", "zagadka-wiezniowie",
    "vec-h-normalizacja-cel", "mvvm-pulapka-logika-w-codebehind",
    "soap-u-utrzymanie-kontraktu", "log-kubki-trucizna", "mat-vhard-1-mieszanie",
    "mat-vhard-3-szeregi", "fil-m-godel", "fil-u-arytoteles-logika",
    "adv-m-pierwiastek-ujemny", "adv-h-zero-jako-ostateczna",
    "adv-v-autorytet-falszywy", "adv-v-zbior-wszystkich-zbiorow",
    "adv-u-dowod-1-rownasie-2",
})


def answerability(task: Any) -> tuple[bool, str]:
    """Werdykt i pochodzenie: ręcznie osądzony lub niepewna heurystyka."""
    if getattr(task, "key", None) in ANSWERABLE_REVIEWED:
        return True, "reviewed_answerable"
    expected = str(getattr(task, "expect", "") or "").lower()
    return (not ("nie da si" in expected or getattr(task, "domain", "") == "adversarial"),
            "heuristic_unverified")



def capability_group(domain: str) -> str:
    """Nieznana domena nie może po cichu udawać grupy algorytmów."""
    for name, domains in CAPABILITY_GROUPS:
        if domain in domains:
            return name
    return "nieznana"


def klasyfikuj_verifier(task: Any) -> VerifierKind:
    """Mapowanie 1786 zadań na 5 verifierów — bez wyników modeli."""
    ev = getattr(task, "evaluator", None)
    if getattr(task, "kind", "text") != "text":
        return VerifierKind.EXEC
    if getattr(task, "key", None) in ANSWERABLE_REVIEWED:
        if getattr(ev, "kind", None) == "numeric":
            return VerifierKind.STRUCTURED
        return VerifierKind.RUBRIC_JUDGE if getattr(ev, "requires", None) else VerifierKind.CONSISTENCY
    expect = str(getattr(task, "expect", "") or "").lower()
    if "nie da si" in expect or getattr(task, "domain", "") in ABSTENTION_DOMAINS:
        return VerifierKind.ABSTENTION
    if getattr(ev, "kind", None) == "numeric":
        return VerifierKind.STRUCTURED
    if getattr(ev, "requires", None) or getattr(task, "key", None) in _TEXT_RUBRIC_KEYS:
        return VerifierKind.RUBRIC_JUDGE
    return VerifierKind.CONSISTENCY


def klasyfikuj_ksztalt(task: Any, answer_schema: dict) -> str:
    """Tylko dane zadania; bez wynikow modeli i bez kalibracji panelowej."""
    if getattr(task, "kind", "text") != "text":
        return "kod"
    typ = answer_schema.get("typ", "string")
    if typ == "number":
        return "liczba"
    if typ == "object":
        return "obiekt"
    if getattr(task, "key", None) in _KSZTALT_Z_KONTRAKTU:
        return _KSZTALT_Z_KONTRAKTU[task.key]
    exp = str(getattr(task, "expect", "") or "")
    if (re.search(r"(?:^|[\s|;])(?:[A-D1-9][:)]|\d+\))", exp)
            or " / " in exp or exp.count(":") >= 2):
        return "wielopolowe"
    return "tekst"


def answer_schema_dla(task: Any) -> dict:
    """TYLKO kształt. Zakaz enum/allowed_values/przykładów/wartości domyślnych."""
    ev = getattr(task, "evaluator", None)
    typ = "string"
    if getattr(ev, "kind", None) == "numeric":
        typ = "number"
    elif getattr(task, "kind", "") in {"json", "object"}:
        typ = "object"
    return {
        "wynik_pole": "wynik",
        "typ": typ,
        "max_chars": min(2000, max(80, int(getattr(task, "max_tokens", 512) or 512) * 4)),
    }
