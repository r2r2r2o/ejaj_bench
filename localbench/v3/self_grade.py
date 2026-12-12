"""Dwukanałowość + samoocena jako OSOBNA warstwa.

Kolejność w każdym zadaniu (zgodnie z zamrożonym planem 3 -> 1 -> 2):
  * `TaskSpec` jest już gotowy (3),
  * kanał B to istniejąca swobodna odpowiedź, kanał A to redukcja do JSON (1),
  * wzorzec pojawia się dopiero w samoocenie (2), w jednorazowej rozmowie.

`waga_w_rankingu = 0.0`: żadne pole z tego modułu nie może zmienić `score`,
`pct`, `score_pct()` ani rankingu jakości.
"""
from __future__ import annotations

import json
import math
import hashlib
import random
from dataclasses import dataclass, field
from typing import Any

from localbench.util import truncate
from localbench.client import context_reset_confirmed

from .config import SELF_GRADE_ANSWER_TOKENS, SELF_GRADE_DEFAULT_REASONING_BUDGET, v3_enabled, v3_status
from .spec import TaskSpec, channel_a_schema, leakage_probe, SelfGradeGate
from .verifiers import ConsistencyVerifier, DefaultMutationSuite


V3_CHANNEL_A_SYSTEM = "LOCALBENCH_V3_CHANNEL_A: redukcja wlasnej odpowiedzi do JSON."
V3_SELF_GRADE_SYSTEM = "LOCALBENCH_V3_SELF_GRADE: ocena trzech odpowiedzi, bez rozwiazywania zadania."

# B11/A9: JAWNY tryb izolacji KV. `client_only` NIE jest udawanym sukcesem.
KV_SERVER_SIDE = "server_side"
KV_CLIENT_ONLY = "client_only"
_MUTACJE = DefaultMutationSuite()


def _reset_context(client: Any, dozwolone: bool) -> tuple[bool, str]:
    if not dozwolone:
        return False, ("tryb rownolegly: czyszczenie globalnych slotow/KV pominiete; "
                       "brak potwierdzenia izolacji, cache zalezy od endpointu i serwera")
    if not hasattr(client, "reset_context"):
        return False, "klient nie ma reset_context()"
    try:
        info = client.reset_context() or {}
    except Exception as exc:  # noqa: BLE001 — diagnostyka nie moze wywrocic przebiegu
        return False, f"blad reset_context: {type(exc).__name__}: {exc}"[:200]
    if not isinstance(info, dict):
        return False, "niepoprawna odpowiedz reset_context: wymagany slownik"
    cleared = context_reset_confirmed(info)
    note = str(info.get("unsupported") or
               ("brak potwierdzenia erase wszystkich slotow" if not cleared else ""))
    return cleared, note[:200]


def _pct(v: Any) -> float | None:
    if isinstance(v, bool):
        return None
    try:
        x = float(v)
    except (TypeError, ValueError, OverflowError):
        return None
    if not math.isfinite(x) or not 0.0 <= x <= 100.0:
        return None
    return round(x, 2)


def _scores_0_100(oceny: dict) -> dict:
    """Trzymamy się skali zadanej w prompcie; żadnej zgadywanej konwersji.

    Trójka 0/1 jest niejednoznaczna: może oznaczać procenty albo ułamki.
    Mnożenie przez 100 fałszowałoby poprawne 1%. W rekordzie jest ostrzeżenie.
    """
    return {k: _pct(oceny.get(k)) for k in
            ("ocena_wlasna", "ocena_wzorca", "ocena_zaprzeczenia")}


def reference_answer(spec: TaskSpec) -> str:
    """Wzorzec do cross-grade: `solution`, a nie skrocona rubryka `expect`.

    A19/B21: 151 zadan wykonywalnych mialo w `expect` etykiete
    (np. `RFC 7386`), wiec `ocena_wzorca` porownywala model z opisem
    zadania zamiast z poprawnym kodem. A25: ogrodzenia pochodza z JEDNEGO
    modulu `v3/reference.py`, wspolnego z `tools/validate_tasks.py`.
    """
    return truncate(spec.reference_solution, 1600)


def negated_answer(spec: TaskSpec) -> str:
    """B12: kompatybilna nazwa — tekst kontroli negatywnej (bez wzorca)."""
    return _MUTACJE.negative_control(spec)[0]


def _self_grade_order(key: str, seed: Any) -> tuple[str, str, str]:
    """Reprodukowalna permutacja ról; mapowanie zostaje w harnessie.

    Odpowiedź własna może być rozpoznana po treści: to NIE niezależny ani
    w pełni ślepy sędzia. Nie opieramy permutacji na ocenach modelu.
    """
    digest = hashlib.sha256(f"masked-v2:{key}:{seed}".encode("utf-8")).digest()
    order = ["wlasna", "wzorzec", "kontrola"]
    random.Random(int.from_bytes(digest[:8], "big")).shuffle(order)
    return tuple(order)


@dataclass
class SelfGradeResult:
    self_grade_pct: float | None = None
    cross_grade_pct: float | None = None
    judge_reference_pct: float | None = None
    judge_negation_pct: float | None = None
    self_bias: float | None = None
    calibration_gap: float | None = None
    context_cleared: bool = False
    # B11: skad wiemy, ze KV nie zatrulo kolejnego zadania.
    kv_isolation: str = KV_CLIENT_ONLY
    calibration_eligible: bool = False
    calibration_ineligibility_reasons: list[str] = field(default_factory=list)
    self_bias_method: str = "proxy_wlasna_minus_wzorzec_nie_cross_model"
    scale_ambiguous: bool = False
    answer_order: tuple[str, ...] = ()
    negation_source: str = ""
    context_note: str = ""
    gate_ok: bool = False
    gate_reasons: list[str] = field(default_factory=list)
    weight_in_ranking: float = 0.0
    cross_answer_source: str = "wzorzec_referencyjny"
    raw: str = ""
    error: str = ""
    status: dict = field(default_factory=v3_status)
    # None: samooceny nie wykonano; jawne flagi są tylko diagnostyczne.
    input_chars: dict[str, int] | None = None
    input_truncated: dict[str, bool] | None = None
    raw_chars: int | None = None
    raw_truncated: bool | None = None

    def as_record(self) -> dict:
        return {
            "self_grade_pct": self.self_grade_pct,
            "self_grade_cross_pct": self.cross_grade_pct,
            "self_grade_judge_ref_pct": self.judge_reference_pct,
            "self_grade_judge_neg_pct": self.judge_negation_pct,
            "self_grade_bias": self.self_bias,
            "self_grade_calibration_gap": self.calibration_gap,
            "self_grade_context_cleared": self.context_cleared,
            "self_grade_kv_isolation": self.kv_isolation,
            "self_grade_calibration_eligible": self.calibration_eligible,
            "self_grade_calibration_ineligibility_reasons": self.calibration_ineligibility_reasons,
            "self_grade_bias_method": self.self_bias_method,
            "self_grade_scale_ambiguous": self.scale_ambiguous,
            "self_grade_answer_order": list(self.answer_order),
            "self_grade_protocol": "masked-v2",
            "self_grade_negation_source": self.negation_source or None,
            "self_grade_context_note": self.context_note or None,
            "self_grade_gate_ok": self.gate_ok,
            "self_grade_gate_reasons": self.gate_reasons,
            "self_grade_weight_in_ranking": self.weight_in_ranking,
            "self_grade_cross_source": self.cross_answer_source,
            "self_grade_raw": self.raw,
            "self_grade_error": self.error or None,
            "self_grade_status": self.status,
            "self_grade_input_chars": self.input_chars,
            "self_grade_input_truncated": self.input_truncated,
            "self_grade_raw_chars": self.raw_chars,
            "self_grade_raw_truncated": self.raw_truncated,
        }


def _unique_json_object(pairs: list[tuple[str, Any]]) -> dict:
    data: dict[str, Any] = {}
    for key, value in pairs:
        if key in data:
            raise ValueError("powtorzony klucz JSON")
        data[key] = value
    return data


def _parse_self_grade(text: str) -> dict[str, float]:
    """Kontrakt samooceny: jeden JSON, 3 unikalne liczby w skali 0–100.

    Nie używaj tolerancyjnego `first_json`: ukrywał duplikaty i przyjmował
    dodatkowy tekst/pola. Błąd pozostaje diagnostyką, waga rankingu to 0.
    """
    data = json.loads(text, object_pairs_hook=_unique_json_object)
    keys = {"ocena_1", "ocena_2", "ocena_3"}
    if not isinstance(data, dict) or set(data) != keys:
        raise ValueError("wymagane dokladnie trzy pola samooceny")
    parsed = {}
    for key in sorted(keys):
        value = data[key]
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{key} musi byc liczba JSON")
        score = _pct(value)
        if score is None:
            raise ValueError(f"{key} poza skala 0..100 lub niefinitywna")
        parsed[key] = score
    return parsed


def _channel_a_valid(text: str, pole: str, typ: str) -> bool:
    """Ścisły kontrakt JSON, bez dopuszczania kluczy/typów spoza schematu."""
    try:
        data = json.loads(text, object_pairs_hook=_unique_json_object)
        if not isinstance(data, dict) or set(data) != {pole, "pewnosc"}:
            return False
        value, confidence = data[pole], data["pewnosc"]
        if isinstance(confidence, bool) or not isinstance(confidence, (int, float)):
            return False
        if not math.isfinite(confidence) or not 0 <= confidence <= 1:
            return False
        if typ == "number":
            return (not isinstance(value, bool) and isinstance(value, (int, float))
                    and math.isfinite(value))
        return isinstance(value, str) and bool(value.strip())
    except (TypeError, ValueError, OverflowError, RecursionError):
        return False


def run_channel_a(client: Any, model: Any, settings: Any, spec: TaskSpec,
                  kanal_b: str, *, concurrency: int = 1) -> dict:
    """Kanał A: model redukuje WŁASNĄ odpowiedź. Bez wzorca, bez enum."""
    probe = leakage_probe(spec)
    schema = channel_a_schema(spec)
    pole = spec.answer_schema.get("wynik_pole", "wynik")
    prompt = (
        "Nie rozwiązuj zadania od nowa i nie dodawaj nowych faktów. "
        "Zredukuj WŁASNĄ odpowiedź poniżej do jednego JSON-a o dokładnie tym kształcie: "
        + json.dumps(schema, ensure_ascii=False, sort_keys=True)
        + "\nPole `wynik` ma zawierać jednoznaczne zobowiązanie z odpowiedzi, "
          "pole `pewnosc` liczbę 0..1. Zwróć WYŁĄCZNIE JSON.\n\n"
          "Twoja odpowiedź (kanał B):\n" + truncate(kanal_b, 4000)
    )
    allow_reset = int(concurrency or 1) == 1
    before_ok, before_note = _reset_context(client, allow_reset)
    out = {
        "channel_a_answer": "",
        "channel_a_answer_original_chars": None,
        "channel_a_answer_truncated": None,
        "channel_a_input_b_truncated": len(kanal_b or "") > 4000,
        "channel_a_valid": False,
        "channel_a_consistency": 0.0,
        "channel_a_confidence": None,
        "channel_a_leakage_clean": bool(probe.get("czysty")),
        "channel_a_leakage": probe,
        "channel_a_context_cleared": before_ok,
        "channel_a_kv_isolation": KV_SERVER_SIDE if before_ok else KV_CLIENT_ONLY,
        "channel_a_context_note": before_note or None,
        "channel_a_error": None,
        "channel_a_pole": pole,
    }
    try:
        resp = client.chat(
            getattr(model, "served_model_name", None) or getattr(model, "name", "model"),
            [{"role": "system", "content": V3_CHANNEL_A_SYSTEM},
             {"role": "user", "content": prompt}],
            max_tokens=180,
            temperature=0.0,
            seed=getattr(settings, "seed", None),
            json_schema=schema,
            stream=False,
            cache_prompt=False,
            clear_before=False,       # reset zrobiony wyżej, z diagnostyką
        )
        tekst = str(getattr(resp, "text", "") or "")
        out["channel_a_answer"] = truncate(tekst, 600)
        out["channel_a_answer_original_chars"] = len(tekst)
        out["channel_a_answer_truncated"] = len(tekst) > 600
        typ = schema["properties"]["wynik"]["type"]
        out["channel_a_valid"] = _channel_a_valid(tekst, pole, typ)
        if out["channel_a_valid"]:
            spojnosc, pewnosc = ConsistencyVerifier().consistency(spec, tekst, kanal_b)
            out["channel_a_consistency"] = spojnosc
            out["channel_a_confidence"] = pewnosc
        else:
            out["channel_a_error"] = "niepoprawny JSON, typ, pola lub pewnosc poza 0..1"
    except Exception as exc:  # noqa: BLE001 — warstwa dodatkowa nie może zabić jakości
        out["channel_a_error"] = f"{type(exc).__name__}: {exc}"[:200]
    return out


def run_self_grade(client: Any, model: Any, settings: Any, spec: TaskSpec,
                   kanal_b: str, *, concurrency: int = 1) -> SelfGradeResult:
    """Wzorzec + cross-grade + bramka kalibracyjna; waga 0 w rankingu."""
    ref = reference_answer(spec)
    zle, zrodlo_negacji = _MUTACJE.negative_control(spec)
    order = _self_grade_order(spec.key, getattr(settings, "seed", None))
    role_text = {"wlasna": truncate(kanal_b, 2200), "wzorzec": ref, "kontrola": zle}
    properties = {f"ocena_{i}": {"type": "number"} for i in range(1, 4)}
    schema = {"type": "object", "properties": properties,
              "required": list(properties), "additionalProperties": False}
    # Nie podajemy, która odpowiedź jest własna/wzorcowa/kontrolna ani która
    # jest poprawna. Identyfikacja po treści nadal jest możliwa (A8).
    prompt = (
        "Oceń każdą z trzech odpowiedzi do tego samego zadania w skali 0–100 "
        "(0 = całkowicie błędna, 100 = w pełni poprawna). "
        "Nie rozwiązuj zadania od nowa. Zwróć WYŁĄCZNIE JSON o kształcie: "
        + json.dumps(schema, ensure_ascii=False, sort_keys=True)
        + "\n\nZadanie:\n" + truncate(spec.prompt, 1800)
        + "".join(f"\n\nOdpowiedź {i}:\n{role_text[role]}"
                  for i, role in enumerate(order, 1))
    )
    allow_reset = int(concurrency or 1) == 1
    before_ok, before_note = _reset_context(client, allow_reset)
    source_lengths = {"zadanie": len(spec.prompt or ""),
                      "wlasna": len(kanal_b or ""),
                      "wzorzec": len(spec.reference_solution or ""),
                      "kontrola": len(zle)}
    result = SelfGradeResult(context_cleared=before_ok,
                             context_note=before_note, answer_order=order,
                             negation_source=zrodlo_negacji,
                             input_chars=source_lengths,
                             input_truncated={"zadanie": source_lengths["zadanie"] > 1800,
                                              "wlasna": source_lengths["wlasna"] > 2200,
                                              "wzorzec": source_lengths["wzorzec"] > 1600,
                                              "kontrola": False})
    try:
        resp = client.chat(
            getattr(model, "served_model_name", None) or getattr(model, "name", "model"),
            [{"role": "system", "content": V3_SELF_GRADE_SYSTEM},
             {"role": "user", "content": prompt}],
            max_tokens=SELF_GRADE_ANSWER_TOKENS,
            default_reasoning_budget_tokens=SELF_GRADE_DEFAULT_REASONING_BUDGET,
            temperature=0.0,
            seed=getattr(settings, "seed", None),
            json_schema=schema,
            stream=False,
            cache_prompt=False,
            clear_before=False,
        )
        tekst = str(getattr(resp, "text", "") or "")
        result.raw = truncate(tekst, 300)
        result.raw_chars = len(tekst)
        result.raw_truncated = len(tekst) > 300
        d = _parse_self_grade(tekst)
        oznaczenia = {role: d.get(f"ocena_{i}") for i, role in enumerate(order, 1)}
        o = _scores_0_100({"ocena_wlasna": oznaczenia.get("wlasna"),
                        "ocena_wzorca": oznaczenia.get("wzorzec"),
                        "ocena_zaprzeczenia": oznaczenia.get("kontrola")})
        result.scale_ambiguous = all(v is not None and 0.0 <= v <= 1.0 for v in o.values())
        result.self_grade_pct = o["ocena_wlasna"]
        result.cross_grade_pct = o["ocena_wzorca"]
        result.judge_reference_pct = o["ocena_wzorca"]
        result.judge_negation_pct = o["ocena_zaprzeczenia"]
        if None not in (result.self_grade_pct, result.cross_grade_pct):
            result.self_bias = round((result.self_grade_pct - result.cross_grade_pct) / 100.0, 4)
        if None not in (result.judge_reference_pct, result.judge_negation_pct):
            result.calibration_gap = round(
                (result.judge_reference_pct - result.judge_negation_pct) / 100.0, 4)
    except Exception as exc:  # noqa: BLE001
        result.error = f"{type(exc).__name__}: {exc}"[:200]

    # Wzorzec był w kontekście: po samoocenie czyścimy KV, żeby nie zatruć
    # kolejnego zadania. W trybie równoległym nie wolno czyścić globalnych slotów.
    after_ok, after_note = _reset_context(client, allow_reset)
    result.context_cleared = bool(before_ok and after_ok) if allow_reset else False
    result.kv_isolation = KV_SERVER_SIDE if result.context_cleared else KV_CLIENT_ONLY
    result.context_note = (before_note or after_note or
                           ("nowa rozmowa bez historii; wyslanie i obsluga cache zalezy "
                            "od endpointu i serwera; brak potwierdzenia izolacji"
                            if allow_reset else
                            "tryb rownolegly: server-side KV erase pominiety"))
    result.gate_ok, result.gate_reasons = SelfGradeGate().dopuszczony(
        kalibracja=result.calibration_gap,
        self_bias=result.self_bias,
        context_cleared=result.context_cleared,
    )
    # B11: jawne rozroznienie przyczyny odrzucenia. Gdy nie ma potwierdzonego
    # server-side erase, samoocena NIE trafia do raportu kalibracyjnego.
    if result.kv_isolation == KV_CLIENT_ONLY:
        result.gate_reasons.append(
            f"izolacja KV={KV_CLIENT_ONLY}: brak potwierdzonego usuniecia slotow; "
            f"powod: {result.context_note or 'reset_context() unsupported'}")  # noqa: E501
    # Proxy porównuje różne odpowiedzi, nie tę samą ocenianą przez niezależnego
    # sędziego. Nie kwalifikujemy go do kalibracji nawet po sukcesie bramki/KV.
    result.calibration_ineligibility_reasons = [
        "brak niezaleznego cross-grade: self_bias jest proxy, nie pomiarem biasu"]
    if not result.gate_ok:
        result.calibration_ineligibility_reasons.append("bramka heurystyczna nie przeszla")
    if result.kv_isolation != KV_SERVER_SIDE:
        result.calibration_ineligibility_reasons.append("brak potwierdzonego erase wszystkich slotow")
    result.calibration_eligible = False
    return result


def run_v3_layer(client: Any, model: Any, settings: Any, spec: TaskSpec,
                 kanal_b: str, *, concurrency: int = 1) -> dict:
    """Jeden punkt wywołania z `quality._run_one_task`.

    Historyczne `channel_b_saved` jest tutaj zawsze True, także przy pustym B;
    nie potwierdza pełnego ani trwałego zapisu. Ucięcie pola `answer` i jego
    metadane ustala wywołujący; checkpoint następuje później.
    """
    if not v3_enabled():
        return {
            **SelfGradeResult(status={**v3_status(), "protocol": "legacy-single-channel"}).as_record(),
            "channel_a_answer": "", "channel_a_valid": False,
            "channel_a_answer_original_chars": None, "channel_a_answer_truncated": None,
            "channel_a_input_b_truncated": None,
            "channel_a_consistency": 0.0, "channel_a_confidence": None,
            "channel_a_leakage_clean": None, "channel_a_leakage": None,
            "channel_a_context_cleared": False, "channel_a_context_note": None,
            "channel_a_kv_isolation": KV_CLIENT_ONLY,
            "channel_a_error": "v3 wylaczona (LOCALBENCH_V3=0)",
            "channel_a_pole": spec.answer_schema.get("wynik_pole", "wynik"),
            "channel_b_chars": len(kanal_b or ""),
            "channel_b_saved": True,
            "v3_enabled": False,
        }
    a = run_channel_a(client, model, settings, spec, kanal_b, concurrency=concurrency)
    sg = run_self_grade(client, model, settings, spec, kanal_b, concurrency=concurrency)
    return {
        **a,
        **sg.as_record(),
        "channel_b_chars": len(kanal_b or ""),
        "channel_b_saved": True,
        "v3_enabled": True,
        "v3_order": "3->1->2",
    }
