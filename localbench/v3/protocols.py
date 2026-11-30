"""Niezależne kontrakty operacji: dane zadania nadal wyłącznie TaskSpec."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Protocol, runtime_checkable
from .spec import TaskSpec
from .classification import VerifierKind

@dataclass(frozen=True)
class Verdict:
    score: float
    correctness: float
    consistency: float = 1.0
    calibration: float = 0.0
    blunder: str = "brak"
    infra: bool = False
    zrodlo: str = "verifier"


@runtime_checkable
class Verifier(Protocol):
    kind: VerifierKind

    def verify(self, spec: TaskSpec, answer: str, kanal_b: str | None = None) -> Verdict:
        ...


@runtime_checkable
class MutationSuite(Protocol):
    def cases(self, spec: TaskSpec) -> list[tuple[str, str, float, float]]:
        ...

    def check(self, spec: TaskSpec, verifier: Verifier) -> tuple[bool, list[str]]:
        ...


@runtime_checkable
class DifficultySource(Protocol):
    def fit(self, panel: dict[str, dict[str, float]],
            evaluated_models: tuple[str, ...] = ()) -> dict[str, tuple[float, float]]:
        ...

    def frozen_hash(self) -> str:
        ...


@runtime_checkable
class Reporter(Protocol):
    """Raport porównawczy operuje na gotowym `results` (B3)."""

    def aggregate(self, results: dict) -> dict:
        ...
