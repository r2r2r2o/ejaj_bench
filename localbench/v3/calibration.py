"""Bramka i nieużywane źródło panelowe; brak aktywnej kalibracji."""
from __future__ import annotations
from dataclasses import dataclass
import hashlib
import json
import math

def _finite_number(x: object) -> bool:
    try:
        return not isinstance(x, bool) and math.isfinite(float(x))
    except (TypeError, ValueError, OverflowError):
        return False


@dataclass
class SelfGradeGate:
    waga_w_rankingu: float = 0.0
    wymagany_context_cleared: bool = True
    prog_kalibracji: float = 0.6
    maksymalny_self_bias: float = 0.05

    def dopuszczony(self, *, kalibracja: float | None, self_bias: float | None,
                    context_cleared: bool) -> tuple[bool, list[str]]:
        problemy: list[str] = []
        if (not _finite_number(kalibracja) or not -1.0 <= float(kalibracja) <= 1.0
                or float(kalibracja) < self.prog_kalibracji):
            problemy.append(f"kalibracja niepoprawna lub {kalibracja!r} < {self.prog_kalibracji}")
        # Potwierdzenie jest jawne, nie dowolnie truthy: np. napis "false"
        # lub liczba 1 nie dowodzą usunięcia kontekstu.
        if self.wymagany_context_cleared and context_cleared is not True:
            problemy.append("brak potwierdzonego czyszczenia KV po wzorcu")
        if (not _finite_number(self_bias) or not -1.0 <= float(self_bias) <= 1.0
                or abs(float(self_bias)) > self.maksymalny_self_bias):
            problemy.append(f"self-serving bias niepoprawny lub {self_bias!r} > {self.maksymalny_self_bias}")
        return not problemy, problemy

    @staticmethod
    def zmierz_self_bias(ocena_wlasnej: float, ocena_cudzej: float) -> float:
        return round(ocena_wlasnej - ocena_cudzej, 4)


def gate_thresholds_snapshot() -> dict[str, float | bool]:
    """Wartości domyślnej bramki; założenia, nie wynik kalibracji."""
    g = SelfGradeGate()
    return {"prog_kalibracji": g.prog_kalibracji,
            "maksymalny_self_bias": g.maksymalny_self_bias,
            "wymagany_context_cleared": g.wymagany_context_cleared,
            "waga_w_rankingu": g.waga_w_rankingu}


class PanelDifficultySource:
    """NIEUŻYWANY prototyp — nie jest gotowy do kalibracji produkcyjnej.

    Przed użyciem wymagane są polityka i walidacja wartości, pokrycia,
    tożsamości modeli oraz pochodzenia hasha. `frozen_hash` opisuje tylko
    ostatnie poprawnie zwrócone wyjście, także po późniejszym wyjątku.
    Nie uruchamiamy panelu bez decyzji użytkownika.
    """

    def __init__(self, minimum_modeli: int = 8):
        self.minimum_modeli = minimum_modeli
        self._hash = "uncalibrated"

    def fit(self, panel: dict[str, dict[str, float]],
            evaluated_models: tuple[str, ...] = ()) -> dict[str, tuple[float, float]]:
        if any(m in panel for m in evaluated_models):
            raise ValueError("panel nie moze zawierac ocenianych modeli — selekcja bylaby kolowa")
        if len(panel) < self.minimum_modeli:
            raise ValueError(f"panel wymaga >= {self.minimum_modeli} modeli")
        klucze = set.intersection(*(set(v) for v in panel.values()))
        out: dict[str, tuple[float, float]] = {}
        for k in klucze:
            s = [v[k] for v in panel.values()]
            p = sum(1 for x in s if x >= 0.999) / len(s)
            srt = sorted(s)
            a = max(0.1, srt[int(0.75 * len(srt))] - srt[int(0.25 * len(srt))])
            out[k] = (round(1.0 - p, 4), round(a, 4))
        self._hash = hashlib.sha256(
            json.dumps(out, sort_keys=True).encode()).hexdigest()[:16]
        return out

    def frozen_hash(self) -> str:
        return self._hash
