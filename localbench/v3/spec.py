"""Jeden deklaratywny interfejs danych v3: TaskSpec.

Dawne importy pozostają re-eksportami tych samych obiektów; klasyfikacja,
sonda, protokoły i nieaktywna kalibracja mają teraz osobne moduły.
"""
from __future__ import annotations
import hashlib
import json
from dataclasses import dataclass, field
from typing import Any

from .classification import (VerifierKind, CAPABILITY_GROUPS, ABSTENTION_DOMAINS,
                             capability_group, klasyfikuj_verifier,
                             klasyfikuj_ksztalt, answer_schema_dla,
                             ANSWERABLE_REVIEWED, answerability)
from .leakage import (STOP, _tokeny, _usun_dane_wejsciowe, LEAKAGE_DECLARATIONS,
                      KSZTALTY, _LICZBA_RE, _NUMERIC_RE, _liczby, _podpis,
                      deklaracje_dla, leakage_probe)
from .calibration import SelfGradeGate, PanelDifficultySource
from .execution import execution_requirement
from .numeric_overlap import public_numeric_overlap

INTERFACE_VERSION = "task-spec-v3"
CALIBRATION_NONE = "uncalibrated"

# A21: rejestr i v3/layer.py wspoldziela jedna nazwe atrybutu cache'u.
# Zaden inny modul nie powinien zgadywac jej literalnie.
SPEC_CACHE_ATTR = "_v3_spec_cache"

# Lokalna kopia wagi z localbench.scoring. Celowo BEZ importu tego modulu:
# `scoring` importuje `tasks`, a `tasks.register()` tworzy TaskSpec. Import
# zwrotny tworzy cykl w momencie, gdy `scoring` jest jeszcze czesciowo
# zainicjalizowany. Wartosci sa identyczne i testowane niezmiennikiem.
_LEVEL_WEIGHT = {1: 1.0, 2: 1.5, 3: 2.0, 4: 3.0, 5: 3.5, 6: 4.0}


def _weight_factor(level: Any) -> float:
    if not level:
        return 1.0
    try:
        lvl = int(level)
    except (TypeError, ValueError):
        return 1.0
    if lvl <= 0:
        return 1.0
    return _LEVEL_WEIGHT.get(lvl, 2.0) ** 0.5


def channel_a_schema(spec: "TaskSpec") -> dict:
    """JSON Schema dla kanału A: struktura, bez żadnej wartości rozwiązania.

    `answer_schema.typ="object"` opisuje kształt odpowiedzi B, ale kanał A
    ma być jednym zobowiązaniem — serializujemy je jako `string`, nie jako
    zagnieżdżony obiekt (B5 z rejestru spostrzeżeń).
    """
    typ = spec.answer_schema.get("typ", "string")
    if typ == "object":
        typ = "string"
    elif typ not in {"string", "number"}:
        typ = "string"
    return {
        "type": "object",
        "properties": {
            "wynik": {"type": typ},
            "pewnosc": {"type": "number"},
        },
        "required": ["wynik", "pewnosc"],
        "additionalProperties": False,
    }


@dataclass(frozen=True)
class TaskSpec:
    """JEDYNY wspólny interfejs implementowany przez pliki zadań — dane."""
    key: str
    domain: str
    level: int
    prompt: str
    verifier_kind: VerifierKind
    answer_schema: dict
    answerable: bool = True
    answerability_status: str = "declared"
    capability_group: str = ""
    interface_version: str = INTERFACE_VERSION

    # Prywatne, harness-only. Nigdy nie trafiają do promptu ani answer_schema.
    expected: Any = field(default=None, repr=False, compare=False)
    claims: tuple[str, ...] = field(default=(), repr=False, compare=False)
    invariants: tuple[str, ...] = field(default=(), repr=False, compare=False)
    forbidden_in_prompt: tuple[str, ...] = field(default=(), repr=False, compare=False)
    legacy_task: Any = field(default=None, repr=False, compare=False)
    # Kanoniczna liczba i tolerancja tylko dla harnessu; NIE w answer_schema.
    numeric_expected: Any = field(default=None, repr=False, compare=False)
    numeric_tolerance: Any = field(default=None, repr=False, compare=False)

    # Kalibracja: ZAMROŻONA jako „brak”. Nie wolno jej wyliczyć z ocenianych modeli.
    panel_D: float = 0.5
    discrimination_a: float = 0.0
    weight_w: float = 1.0
    penalty_lambda: float = 0.0
    blunder_quantile: float = 0.35
    calibration_status: str = CALIBRATION_NONE
    source_path: str = ""
    # B20: deklaratywny ksztalt odpowiedzi; domyslny dla kontrolek 5/5.
    leakage_shape: str = "tekst"
    leakage: dict = field(default_factory=dict, repr=False, compare=False)
    # Na końcu, by nie zmieniać pozycyjnego API istniejących pól.
    execution_requirement: str = "unknown"

    @classmethod
    def from_task(cls, task: Any, source_path: str = "") -> "TaskSpec":
        """ Jedno zadanie = jeden spec. Kolejność w pliku: 3 -> 1 -> 2."""
        from localbench.tasks import build_user_prompt

        prompt = build_user_prompt(task)
        # `expected` pozostaje KROTKA odpowiedzia kanoniczna: uzywa jej
        # StructuredVerifier i DefaultMutationSuite. Nie zamieniamy jej na
        # dlugi `solution` (A19: to zepsuloby porownanie wyniku z wzorcem).
        expected = getattr(task, "expect", None) or getattr(task, "solution", None)
        schema = answer_schema_dla(task)
        ksztalt = klasyfikuj_ksztalt(task, schema)
        forbidden = deklaracje_dla(task, ksztalt, prompt)
        spec = cls(
            key=str(getattr(task, "key", "") or ""),
            domain=str(getattr(task, "domain", "") or ""),
            level=int(getattr(task, "level", 0) or 0),
            prompt=prompt,
            verifier_kind=klasyfikuj_verifier(task),
            answer_schema=schema,
            answerable=answerability(task)[0],
            answerability_status=answerability(task)[1],
            execution_requirement=execution_requirement(task),
            capability_group=capability_group(str(getattr(task, "domain", "") or "")),
            expected=expected,
            numeric_expected=getattr(getattr(task, "evaluator", None), "expected", None),
            numeric_tolerance=getattr(getattr(task, "evaluator", None), "tolerance", None),
            forbidden_in_prompt=forbidden,
            legacy_task=task,
            weight_w=_weight_factor(getattr(task, "level", 0)),
            source_path=source_path,
            leakage_shape=ksztalt,
        )
        object.__setattr__(spec, "leakage", leakage_probe(spec))
        return spec

    @property
    def verifier_expected(self) -> Any:
        """A23: KROTKA odpowiedz kanoniczna dla StructuredVerifier/MutationSuite.

        To NIE jest pelny wzorzec do cross-grade. Nie wolno jej podmieniac
        na `solution` (A19: zepsuloby porownanie wyniku z wzorcem).
        """
        return self.expected

    @property
    def reference_solution(self) -> str:
        """A23/A25: autorytatywny, ogrodzony wzorzec do cross-grade."""
        from .reference import reference_solution as _zbuduj
        task = self.legacy_task
        if task is None:
            return str(self.expected or "")
        return str(_zbuduj(task) or self.expected or "")

    def prompt_dla_modelu(self) -> str:
        """Co widzi model. `expected` i `forbidden_in_prompt` NIE przechodzą."""
        return self.prompt + "\n\n" + json.dumps(
            self.answer_schema, ensure_ascii=False, sort_keys=True)

    def expected_sha256(self) -> str:
        return hashlib.sha256(str(self.expected or "").encode("utf-8")).hexdigest()[:16]

    def forbidden_sha256(self) -> str:
        return hashlib.sha256(" ".join(self.forbidden_in_prompt).encode("utf-8")).hexdigest()[:16]

    def to_public_dict(self) -> dict:
        """Manifest/RunSpec bez jawnych wartości referencyjnych.

        Niesolone hashe krótkich wartości można odgadnąć słownikowo; nie są
        zabezpieczeniem poufności ani dowodem autentyczności.
        """
        return {
            "key": self.key,
            "domain": self.domain,
            "level": self.level,
            "verifier_kind": self.verifier_kind.value,
            "answer_schema": dict(self.answer_schema),
            "answerable": self.answerable,
            "answerability_status": self.answerability_status,
            "execution_requirement": self.execution_requirement,
            "capability_group": self.capability_group,
            "interface_version": self.interface_version,
            "calibration_status": self.calibration_status,
            "panel_D": self.panel_D,
            "discrimination_a": self.discrimination_a,
            "weight_w": self.weight_w,
            "penalty_lambda": self.penalty_lambda,
            "source_path": self.source_path,
            # B20: ksztalt jest jawny; surowe wartosci deklaracji NIE sa.
            "leakage_shape": self.leakage_shape,
            "expected_sha256": self.expected_sha256(),
            "forbidden_in_prompt_sha256": self.forbidden_sha256(),
            # B4: surowe `przecieki` pochodzą z `expected` i NIE mogą trafić
            # do publicznego manifestu. Zostawiamy tylko fakt, licznik i hash.
            "leakage": {
                "czysty": bool(self.leakage.get("czysty")),
                "przecieki_count": len(self.leakage.get("przecieki") or []),
                "przecieki_sha256": hashlib.sha256(
                    " ".join(str(x) for x in (self.leakage.get("przecieki") or []))
                    .encode("utf-8")).hexdigest()[:16],
                "schema_z_enum": bool(self.leakage.get("schema_z_enum")),
                # Brak nowego pola dla poprawnych starych speców zachowuje ich ID.
                **({"schema_z_zakazanymi_polami": True}
                   if self.leakage.get("schema_z_zakazanymi_polami") else {}),
                "zadeklarowanych_tokenow": int(
                    self.leakage.get("zadeklarowanych_tokenow") or 0),
                # Kolizja z danymi nie zmienia `czysty`; zero pomijamy dla
                # zgodności publicznej reprezentacji istniejących speców.
                **({"deklaracje_w_blokach_count": int(self.leakage["deklaracje_w_blokach_count"])}
                   if self.leakage.get("deklaracje_w_blokach_count") else {}),
                "zadeklarowane_numeric_count": int(
                    self.leakage.get("zadeklarowane_numeric_count") or 0),
                # Zero pomijamy dla zgodności istniejących speców; brak pola
                # nie dowodzi wykonania skanowania. Unknown pozostaje jawny.
                **({"zbieznosc_numeryczna": sygnal}
                   if (sygnal := public_numeric_overlap(
                       self.leakage.get("zbieznosc_numeryczna"))) is not None else {}),
                "ksztalt": str(self.leakage.get("ksztalt") or self.leakage_shape),
                "prompt_zawiera_expected": bool(
                    self.leakage.get("prompt_zawiera_expected")),
                "sygnatura_w_prompcie": bool(
                    self.leakage.get("sygnatura_w_prompcie")),
                "zasada": str(self.leakage.get("zasada") or ""),
            },
        }


# Protokoly importuja rzeczywisty TaskSpec w czasie wykonania, wiec nie
# mozemy importowac ich przed zdefiniowaniem TaskSpec. Leniwy reeksport
# zachowuje dawne importy i usuwa cykl, niezaleznie od kolejnosci importow.
_PROTOCOL_EXPORTS = frozenset({"Verdict", "Verifier", "MutationSuite", "DifficultySource", "Reporter"})


def __getattr__(name: str):
    if name in _PROTOCOL_EXPORTS:
        from . import protocols
        return getattr(protocols, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


__all__ = tuple(name for name in globals() if not name.startswith("_")) + tuple(sorted(_PROTOCOL_EXPORTS))
