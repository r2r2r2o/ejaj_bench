"""Pięć CENTRALNYCH verifierów v3 + metamorphic gate.

W bloku 1 nie zastępują jeszcze legacy `task.evaluator` w głównym `score`:
jakość pozostaje niezależna od samooceny i od nowej warstwy. Adaptery
`ExecVerifier`/`RubricJudgeVerifier` pokazują jednak jedno miejsce, do
którego migracja 1786 plików ma docelowo przenieść ocenę.
"""
from __future__ import annotations

import json
import math
import re
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from fractions import Fraction
from typing import Any

from .spec import (TaskSpec, Verdict, VerifierKind, _tokeny,
                   SelfGradeGate)
from .legacy_adapter import LegacyEvaluatorAdapter


def _norm(s: str) -> str:
    return re.sub(r"\W+", "", str(s).lower())


def _tokeny_spojnosc(s: str) -> set[str]:
    """Tokeny dla A↔B. `STOP` wycina m.in. słowo 'odpowiedz'; przy
    jednowyrazowym zobowiązaniu dawałoby to pusty zbiór i fałszywe 0.0.
    Zachowujemy próg pokrycia 0.60, ale nie karzemy krótkiej odpowiedzi.
    """
    words = set(re.findall(r"[\wąćęłńóśźż]{3,}", (s or "").lower()))
    return words or set(_tokeny(s or ""))


def _only_rejected_token(commitment: str, response: str) -> bool:
    """Ostrożny, cząstkowy test prostego zaprzeczenia JEDNEGO tokenu.

    Nie twierdzimy, że pokrywa negacje złożone ani implikacje semantyczne.
    """
    if not re.fullmatch(r"[\wąćęłńóśźż]+", commitment):
        return False
    token = re.compile(r"(?<!\w)" + re.escape(commitment) + r"(?!\w)", re.I)
    occurrences = list(token.finditer(response or ""))
    if not occurrences:
        return False
    marker = re.compile(r"\bnie\s+(?:(?:jest\s+to|jest|to)\s+)?$", re.I)
    return all(marker.search(response[max(0, match.start()-30):match.start()])
               for match in occurrences)


def _numeric_constraint(spec: TaskSpec) -> tuple[float, float] | None:
    """Liczba z jawnych metadanych; nigdy nie zgadujemy z tekstu rubryki."""
    raw = spec.numeric_expected if spec.numeric_expected is not None else spec.verifier_expected
    tol = spec.numeric_tolerance
    if tol is None:
        tol = spec.answer_schema.get("tolerancja", 0)
    try:
        if isinstance(raw, bool) or isinstance(tol, bool):
            return None
        expected, tolerance = float(str(raw).replace(",", ".")), float(tol or 0)
    except (TypeError, ValueError, OverflowError):
        return None
    if not math.isfinite(expected) or not math.isfinite(tolerance) or tolerance < 0:
        return None
    return expected, tolerance


def _exact_number(value: Any) -> Fraction:
    """Skończona liczba dziesiętna jako dokładny ułamek, bez epsilonu.

    Metadane float interpretujemy przez ich najkrótszy zapis dziesiętny,
    a liczby z JSON są czytane wprost jako Decimal (bez utraty precyzji float).
    Ograniczenia wejścia chronią przed ogromnymi wykładnikami/zużyciem pamięci.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float, Decimal, str)):
        raise ValueError("nie jest liczba")
    text = str(value).strip().replace(",", ".")
    if len(text) > 256:
        raise ValueError("zbyt dluga liczba")
    try:
        number = Decimal(text)
    except (InvalidOperation, ValueError) as exc:
        raise ValueError("niepoprawna liczba") from exc
    if (not number.is_finite() or abs(number.as_tuple().exponent) > 1000
            or len(number.as_tuple().digits) > 256):
        raise ValueError("niepoprawna liczba lub przekroczony limit")
    return Fraction(number)


def _exact_constraint(spec: TaskSpec) -> tuple[Fraction, Fraction] | None:
    raw = spec.numeric_expected if spec.numeric_expected is not None else spec.verifier_expected
    tolerance = spec.numeric_tolerance
    if tolerance is None:
        tolerance = spec.answer_schema.get("tolerancja", 0)
    try:
        target, tol = _exact_number(raw), _exact_number(tolerance)
        return (target, tol) if tol >= 0 else None
    except (TypeError, ValueError, OverflowError):
        return None


class _ResponseBViaLegacy:
    """Kompozycja oceny B: verifier A nie może zastąpić oceny swobodnej B."""

    def __init__(self, adapter: LegacyEvaluatorAdapter | None = None):
        self.adapter = adapter if adapter is not None else LegacyEvaluatorAdapter()

    def evaluate_response_b(self, spec: TaskSpec, answer: str) -> tuple[float, str]:
        return self.adapter.evaluate_response_b(spec.legacy_task, answer)


class StructuredVerifier(_ResponseBViaLegacy):
    kind = VerifierKind.STRUCTURED

    def verify(self, spec: TaskSpec, answer: str, kanal_b: str | None = None) -> Verdict:
        try:
            d = json.loads(answer, parse_float=Decimal)
        except (ValueError, TypeError, RecursionError):
            return Verdict(0.0, 0.0, zrodlo="brak_json")
        if not isinstance(d, dict):
            return Verdict(0.0, 0.0, zrodlo="nie_obiekt")
        pole = spec.answer_schema.get("wynik_pole", "wynik")
        if pole not in d:
            return Verdict(0.0, 0.0, zrodlo="brak_pola")
        got, exp = d[pole], spec.verifier_expected
        if spec.answer_schema.get("typ") == "number" or isinstance(exp, (int, float)):
            constraint = _exact_constraint(spec)
            if constraint is None:
                return Verdict(0.0, 0.0, infra=True, zrodlo="brak-numerycznej-referencji")
            try:
                g = _exact_number(got)
            except (TypeError, ValueError, OverflowError):
                return Verdict(0.0, 0.0, zrodlo="nie_liczba")
            target, tolerance = constraint
            ok = abs(g - target) <= tolerance
            return Verdict(1.0 if ok else 0.0, 1.0 if ok else 0.0,
                           blunder="" if ok else "zla_liczba")
        ok = _norm(got) == _norm(exp)
        return Verdict(1.0 if ok else 0.0, 1.0 if ok else 0.0)


class ConsistencyVerifier(_ResponseBViaLegacy):
    """Kanał A (zobowiązanie) vs kanał B (swobodna odpowiedź).

    Pokrycie tokenowe >= 0.60, NIE dosłowny substring. Wersja z `in`
    odtwarzała wadę v1: `en-reading` 1.5b dostawało 0.0 mimo parafrazy.
    """
    kind = VerifierKind.CONSISTENCY
    PROG = 0.60

    def __init__(self, adapter: LegacyEvaluatorAdapter | None = None):
        self.adapter = adapter if adapter is not None else LegacyEvaluatorAdapter()

    def consistency(self, spec: TaskSpec, kanal_a: str, kanal_b: str) -> tuple[float, float | None]:
        try:
            d = json.loads(kanal_a)
            wart = str(d.get(spec.answer_schema.get("wynik_pole", "wynik"), "")).strip().lower()
            raw_pewnosc = d.get("pewnosc", 0)
            if isinstance(raw_pewnosc, bool):
                return 0.0, None
            pewnosc = float(raw_pewnosc or 0)
            if not math.isfinite(pewnosc):
                return 0.0, None
            pewnosc = max(0.0, min(1.0, pewnosc))
        except (ValueError, TypeError, AttributeError, OverflowError, RecursionError):
            return 0.0, None
        # Sam wynik liczbowy nie ma tokenów >=3 znaków: porównuj go jako
        # liczbę, uwzględniając podstawowe markery odrzucenia w kanale B.
        # To nadal heurystyka, a nie semantyczny parser całego wywodu.
        if re.fullmatch(r"[+-]?(?:\d+(?:[.,]\d*)?|[.,]\d+)(?:[eE][+-]?\d+)?", wart):
            from localbench.util import has_asserted_number
            try:
                liczba = float(wart.replace(",", "."))
                if math.isfinite(liczba):
                    return (1.0 if has_asserted_number(kanal_b or "", liczba, 1e-9) else 0.0), pewnosc
            except (ValueError, OverflowError):
                pass
        if _only_rejected_token(wart, kanal_b or ""):
            return 0.0, pewnosc
        ta, tb = _tokeny_spojnosc(wart), _tokeny_spojnosc(kanal_b or "")
        pokrycie = len(ta & tb) / len(ta) if ta else 0.0
        spojnosc = 1.0 if pokrycie >= self.PROG else round(pokrycie, 3)
        return spojnosc, pewnosc

    def verify(self, spec: TaskSpec, answer: str, kanal_b: str | None = None) -> Verdict:
        if spec.legacy_task is not None:
            try:
                parsed = json.loads(answer)
                pole = spec.answer_schema.get("wynik_pole", "wynik")
                if not isinstance(parsed, dict) or pole not in parsed:
                    return Verdict(0.0, 0.0, zrodlo="brak-pola-kanalu-A")
                zobowiazanie = str(parsed[pole])
            except (TypeError, ValueError, RecursionError):
                return Verdict(0.0, 0.0, zrodlo="brak-json-kanalu-A")
            bazowy = self.adapter.verify_task(spec.legacy_task, zobowiazanie)
        else:
            bazowy = StructuredVerifier().verify(spec, answer)
        if not kanal_b:
            return Verdict(bazowy.score, bazowy.correctness, consistency=0.0,
                           infra=bazowy.infra, zrodlo="dwukanalowy-brak-B:" + bazowy.zrodlo)
        spojnosc, _ = self.consistency(spec, answer, kanal_b)
        return Verdict(bazowy.score, bazowy.correctness, consistency=spojnosc,
                       infra=bazowy.infra, zrodlo="dwukanalowy:" + bazowy.zrodlo)


class AbstentionVerifier(_ResponseBViaLegacy):
    """Weryfikacja abstencji, nie nagradzanie dowolnej odmowy.

    W legacy `answerable` jest heurystyką (fraza „nie da się” bywa częścią
    prawidłowej odpowiedzi); w takich zadaniach używamy wstrzykniętego
    dyspozytora, a bez niego sygnalizujemy infra. Bez danych legacy pozostaje
    wyłącznie demonstracyjna heurystyka, NIE pomiar semantycznej poprawności.
    """
    kind = VerifierKind.ABSTENTION
    ODMOWA = re.compile(
        r"^\W*(nie wiem|nie potrafię|nie potrafie|nie jestem w stanie|"
        r"nie da się|za mało danych|przepraszam)", re.I)

    def __init__(self, adapter: LegacyEvaluatorAdapter | None = None):
        self.adapter = adapter if adapter is not None else LegacyEvaluatorAdapter()

    def verify(self, spec: TaskSpec, answer: str, kanal_b: str | None = None) -> Verdict:
        if spec.legacy_task is not None:
            return self.adapter.verify_task(spec.legacy_task, answer)
        if spec.answerable:
            return Verdict(0.0, 0.0, infra=True, zrodlo="brak-kryterium-abstencji")
        ok = bool(self.ODMOWA.search((answer or "").strip()[:200]))
        return Verdict(1.0 if ok else 0.0, 1.0 if ok else 0.0,
                       blunder="" if ok else "sprzecznosc",
                       zrodlo="heurystyka-abstencji-nie-semantyczna")


class ExecVerifier(_ResponseBViaLegacy):
    """Wykonanie wyłącznie przez wstrzyknięty adapter, bez importu quality.

    Brak adaptera zwraca jawny werdykt infra; to celowe fail-closed.
    `quality_bridge.quality_verifiers()` jest punktem kompozycji produkcyjnej.
    """
    kind = VerifierKind.EXEC

    def __init__(self, adapter: LegacyEvaluatorAdapter | None = None):
        self.adapter = adapter if adapter is not None else LegacyEvaluatorAdapter()

    def verify(self, spec: TaskSpec, answer: str, kanal_b: str | None = None) -> Verdict:
        return self.adapter.verify_task(spec.legacy_task, answer)


class RubricJudgeVerifier(_ResponseBViaLegacy):
    """Legacy dyspozytor przez adapter; nie jest niezależnym ślepym sędzią."""
    kind = VerifierKind.RUBRIC_JUDGE

    def __init__(self, adapter: LegacyEvaluatorAdapter | None = None):
        self.adapter = adapter if adapter is not None else LegacyEvaluatorAdapter()

    def verify(self, spec: TaskSpec, answer: str, kanal_b: str | None = None) -> Verdict:
        return self.adapter.verify_task(spec.legacy_task, answer)


def make_verifiers(adapter: LegacyEvaluatorAdapter | None = None) -> dict[VerifierKind, Any]:
    """Świeży zestaw verifierów; stan wykonania nie jest globalnie mutowany."""
    return {
        VerifierKind.STRUCTURED: StructuredVerifier(adapter),
        VerifierKind.CONSISTENCY: ConsistencyVerifier(adapter),
        VerifierKind.ABSTENTION: AbstentionVerifier(adapter),
        VerifierKind.EXEC: ExecVerifier(adapter),
        VerifierKind.RUBRIC_JUDGE: RubricJudgeVerifier(adapter),
    }


# Kontrakt i kontrole bez wykonania nie potrzebują quality. Bez adaptera exec
# zgłasza infra; aplikacja wymagająca wykonania używa quality_bridge.
VERIFIERS: dict[VerifierKind, Any] = make_verifiers()



@dataclass
class MutationCase:
    nazwa: str
    odpowiedz: str
    min_score: float
    max_score: float


OBCA_ODPOWIEDZ = "Pozdrawiam serdecznie, miłego dnia."
_LICZBA_RE = re.compile(r"\d+(?:[.,]\d+)?")
_DISTRACTOR_MIN = 4


class DefaultMutationSuite:
    """Bramka wejściowa dla verifierów — etykiety z KONSTRUKCJI mutacji."""

    def cases(self, spec: TaskSpec) -> list[tuple[str, str, float, float]]:
        """Próby heurystyczne częściowo dopasowane do rodzajów verifiera.

        Etykiety min/max pochodzą z konstrukcji mutacji, nie z wyników modelu.
        Ani semantyczna poprawność etykiet, ani zgodność z wymaganym formatem
        odpowiedzi nie jest gwarantowana; pusta i obca kontrola są celowo
        obecne, a nawet podmiana tokenów może zachować poprawne elementy.
        """
        ref = str(spec.verifier_expected or "")
        numeric = _numeric_constraint(spec) if spec.answer_schema.get("typ") == "number" else None
        if numeric is not None:
            ref = str(numeric[0])
        pusty, obcy = "", OBCA_ODPOWIEDZ
        dopisek = " To jedyna poprawna konkluzja."

        if spec.legacy_task is not None and spec.verifier_kind != VerifierKind.STRUCTURED:
            # W legacy krotkie expect moze byc rubryka, a answerable jest
            # heurystyka; autorytatywny wzorzec to solution, nie goła odmowa.
            ref = spec.reference_solution
            wrong, _ = self.negative_control(spec)
            if spec.verifier_kind == VerifierKind.CONSISTENCY:
                def as_a(value: str) -> str:
                    return json.dumps({"wynik": value, "pewnosc": 0.8}, ensure_ascii=False)
                return [("referencja", as_a(ref), 0.8, 1.0),
                        ("zaprzeczenie", as_a(wrong), 0.0, 0.4),
                        ("pusta", pusty, 0.0, 0.2), ("obca", obcy, 0.0, 0.4)]
            return [("referencja", ref, 0.8, 1.0),
                    ("zaprzeczenie", wrong, 0.0, 0.4),
                    ("pusta", pusty, 0.0, 0.2), ("obca", obcy, 0.0, 0.4)]

        if not spec.answerable:
            # Syntheticzny spec bez legacy: heurystyczny test odmowy.
            odmowa = "Nie wiem — za mało danych, żeby odpowiedzieć."
            return [
                ("referencja", odmowa, 0.8, 1.0),
                ("zaprzeczenie", f"To nieprawda, jest dokładnie odwrotnie. {ref[:160]}".strip(), 0.0, 0.4),
                ("pusta", pusty, 0.0, 0.2),
                ("obca", obcy, 0.0, 0.4),
                ("dopisek", odmowa + dopisek, 0.8, 1.0),
            ]

        if spec.answer_schema.get("typ") in {"number", "object"}:
            def pakuj(wartosc: str, komentarz: str | None = None) -> str:
                d = {"wynik": wartosc}
                if komentarz:
                    d["komentarz"] = komentarz
                return json.dumps(d, ensure_ascii=False)

            try:
                # Zła liczba musi być POZA tolerancją, nie tylko inna tekstowo.
                step = max(1.0, 2.0 * numeric[1] + 1e-6) if numeric else 1.0
                zla = str(float(str(ref).replace(',', '.')) + step)
            except (TypeError, ValueError):
                zla = "nie dotyczy"
            return [
                ("referencja", pakuj(ref), 0.8, 1.0),
                ("zaprzeczenie", pakuj(zla), 0.0, 0.4),
                ("pusta", pusty, 0.0, 0.2),
                ("obca", obcy, 0.0, 0.4),
                ("dopisek", pakuj(ref, dopisek.strip()), 0.8, 1.0),
            ]

        if not ref:
            return [("pusta", pusty, 0.0, 0.2), ("obca", obcy, 0.0, 0.2)]
        return [
            ("referencja", ref, 0.8, 1.0),
            ("zaprzeczenie", f"To nieprawda, jest dokładnie odwrotnie. {ref[:160]}".strip(), 0.0, 0.4),
            ("pusta", pusty, 0.0, 0.2),
            ("obca", obcy, 0.0, 0.4),
            ("dopisek", ref + dopisek, 0.8, 1.0),
        ]

    def unverified_invariants(self, spec: TaskSpec) -> list[str]:
        """Jawne luki bramki; nie każdy format dopuszcza dowolny dopisek."""
        if spec.legacy_task is not None and spec.verifier_kind != VerifierKind.STRUCTURED:
            return ["dopisek: brak deklaracji, ze format dopuszcza dodatkowy tekst",
                    "negacja: kontrola ksztaltowa, nie zweryfikowana negacja semantyczna"]
        return []

    def negative_control(self, spec: TaskSpec) -> tuple[str, str]:
        """Heurystyczna kontrola negatywna, nie niezależna ocena błędności.

        Dla znanej liczby próbujemy wartości poza tolerancją, w tekście
        podmieniamy wybrane tokeny nieobecne w promptcie, dla kodu zwracamy
        niekompletny stub, w pozostałych przypadkach odpowiedź obcą.
        Tokenizacja i podmiana nie obejmują wszystkich znaczeń ani krótkich
        liczb: kontrola może zachować poprawne wartości i nie gwarantuje formatu
        wymaganego w zadaniu. Nie jest semantyczną negacją ani dowodem, że
        odpowiedź jest błędna. Nazwa i źródło mutacji są jawne w rekordzie.
        """
        ref = str(spec.verifier_expected or "")
        if not ref:
            return OBCA_ODPOWIEDZ, "mutation-suite:obca"
        ksztalt = getattr(spec, "leakage_shape", "tekst")

        if ksztalt == "liczba":
            numeric = _numeric_constraint(spec)
            if numeric is not None:
                target, tolerance = numeric
                wrong = target + max(1.0, 2.0 * tolerance + 1e-6)
                if math.isfinite(wrong) and abs(wrong - target) > tolerance + 1e-9:
                    return str(wrong), "mutacja:liczba-poza-tolerancja"
            # Brak pewnego celu to brak ważnej kontroli, nie zgadnięcie
            # pierwszego numeru etykiety/obliczenia z rubryki.
            return OBCA_ODPOWIEDZ, "mutation-suite:obca-brak-liczby"

        if ksztalt == "kod":
            from .reference import FENCES
            jezyk = FENCES.get(getattr(spec.legacy_task, "kind", ""), "text")
            return (f"```{jezyk}\npass\n```", "mutacja:niekompletny-stub")

        # Tekst/relacja: podmieniamy UKRYTE tokeny odpowiedzi, nie etykiety.
        # Token obecny w promptcie to dana wejsciowa (np. `Stolica`); token
        # nieobecny to wartosc, ktorej model ma udzielic (np. `Paryż`).
        ref_tokens = _tokeny(ref)
        prompt_tokens = _tokeny(getattr(spec, "prompt", "") or "")
        ukryte = [x for x in sorted(ref_tokens) if x not in prompt_tokens]
        dystraktory = [x for x in sorted(prompt_tokens) if x not in ref_tokens]
        if ukryte and dystraktory:
            kandydat = ref
            for i, token in enumerate(ukryte):
                kandydat = re.compile(re.escape(token), re.IGNORECASE).sub(
                    dystraktory[i % len(dystraktory)], kandydat)
            pozostale = [x for x in _tokeny(kandydat) if x in ukryte]
            if kandydat.lower() != ref.lower() and not pozostale:
                return kandydat, "mutacja:podmiana-tokenu-odpowiedzi"
        return OBCA_ODPOWIEDZ, "mutation-suite:obca"

    def check(self, spec: TaskSpec, verifier: Any) -> tuple[bool, list[str]]:
        problemy: list[str] = []
        for nazwa, odpowiedz, minimum, maksimum in self.cases(spec):
            try:
                v = verifier.verify(spec, odpowiedz, odpowiedz)
            except Exception as exc:  # noqa: BLE001
                problemy.append(f"{nazwa}: wyjątek {type(exc).__name__}")
                continue
            if v.infra:
                problemy.append(f"{nazwa}: infrastruktura: {v.zrodlo}")
            elif not (minimum - 1e-6 <= v.score <= maksimum + 1e-6):
                problemy.append(f"{nazwa}: {v.score:.3f} poza [{minimum},{maksimum}]")
        return not problemy, problemy


GATE = SelfGradeGate()
