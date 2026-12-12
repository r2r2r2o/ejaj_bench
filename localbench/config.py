"""Modele ladowane z pliku YAML."""
from __future__ import annotations

import os
import math
import dataclasses
from dataclasses import dataclass, field
from typing import Any

import yaml


DEFAULT_MODELS_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "models.yaml")
LAYERS = ("speed", "quality", "swe")
# Jawna polityka benchmarku, nie limity odczytane z modelu.
REASONING_BUDGETS = {
    "none": 0,
    "minimal": 128,
    "low": 512,
    "medium": 1024,
    "high": 2048,
    "xhigh": 4096,
    "max": 8192,
}
REASONING_EFFORTS = tuple(REASONING_BUDGETS)


@dataclass
class ModelConfig:
    name: str
    base_url: str = "http://127.0.0.1:8080"
    api_key: str = "no-key"
    model_id: str | None = None          # inne niz `name` (np. alias w routerze)
    skip_quality: bool = False
    skip_swe: bool = False
    source: str | None = None            # pochodzenie modelu (autor/quant), do raportu
    file: str | None = None              # sciezka do GGUF (uzupelniana przez autobench)
    server_args: str | None = None       # flagi uzyte do uruchomienia llama-server (do raportu)
    extra: dict[str, Any] = field(default_factory=dict)

    @property
    def served_model_name(self) -> str:
        return self.model_id or self.name


@dataclass
class Settings:
    timeout_s: int = 900
    temperature: float = 0.0
    seed: int = 42
    # Pułap na `max_tokens` ZADANIA. Do 2026-11 był 1024 — ale zadania H/V/U
    # potrzebują więcej (bielik: mediana zużycia w uciętych = 1.00 limitu),
    # a pomiary po podniesieniu limitów w rejestrze pokazały zapotrzebowanie
    # do 2100. Cap ma chronić przed rozjechanym zadaniem, nie ucinać treści.
    max_tokens_quality: int = 2304
    # Ile znaków ODPOWIEDZI trafia do pliku wyniku. Do 2026-11 było 1500 — za mało
    # dla zadań H/V/U, gdzie sam wynik z uzasadnieniem zajmuje 2–4 tys. znaków,
    # a raport pokazywał urwany tekst i nie dało się ocenić, czy model naprawdę
    # odpowiedział (audyt 20261111: 103 odpowiedzi ucięte w połowie zdania).
    # Koszt: ~1,5 kB na zadanie w JSON-ie, przy 1390 zadaniach ok. 2 MB.
    answer_chars: int = 6000
    concurrency: int = 1
    # Kolejność zadań: domyślnie przemieszana (równo rozłożony koszt → wiarygodna ETA
    # i równe obciążenie przy --jobs). `--no-shuffle` wraca do kolejności rejestru.
    shuffle: bool = True
    shuffle_seed: int | None = 42
    results_dir: str = "results"
    swe_budget_steps: int = 12
    swe_test_timeout_s: int = 120
    # Próba resetu przed kanałem B (poza trybem równoległym); nie dowodzi
    # izolacji KV. False nie wyłącza prób resetu kanału A i samooceny v3.
    reset_context_per_task: bool = True
    continue_on_errors: bool = False
    # Sufit bazowego budżetu pojedynczego zadania; jawne reasoning_effort
    # może dołożyć budżet rozumowania do limitu wysyłanego do serwera.
    max_tokens_cap: int = 2400
    # piaskownica: limity dla kodu z odpowiedzi modelu
    sandbox_timeout_s: int = 60
    sandbox_memory_mb: int = 1024
    models: list[ModelConfig] = field(default_factory=list)
    reasoning_effort: str | None = None  # None = nie wysyłaj nadpisania do serwera


def completion_limits(
    answer_tokens: int, effort: str | None, *, default_reasoning_budget_tokens: int = 0,
) -> dict[str, int]:
    """Limity żądania czatu: budżet odpowiedzi plus miejsce na rozumowanie."""
    budget = default_reasoning_budget_tokens if effort is None else REASONING_BUDGETS.get(effort, 0)
    limits = {"max_tokens": answer_tokens + budget}
    if budget:
        limits["reasoning_budget_tokens"] = budget
    return limits


def settings_snapshot(settings, **ekstra) -> dict[str, Any]:
    """(#89, P1) Wspólny obraz skalarnych pól przekazanego obiektu ustawień.

    To nie jest dowód wszystkich efektywnych parametrów pomiaru. Niezależne
    nadpisania warstw mogą nie występować w `settings`, a `autobench` zapisuje
    tu obiekt rodzica, który może różnić się od ustawień podprocesów. Pola
    nieskalarne i `models` są pomijane, także celowo ze względu na sekrety.

    Ocena zewnętrzna, P1: „Introduce one immutable effective RunSpec ... model/
    config identity, exact submitted prompts and limits ... Preserve source
    provenance; do not infer it from display strings or current registry state".
    Do #89 `runner._settings_dict()` i `autobench._meta()` zapisywały w `meta`
    tylko 6 z ~20 pól `Settings`: znikały m.in. `max_tokens_cap`, `concurrency`,
    `shuffle_seed`, `answer_chars`, `reset_context_per_task`,
    `continue_on_errors` i limity piaskownicy. Dwa pliki wynikowe wyglądały na
    identycznie skonfigurowane, choć mierzono je inną liczbą wątków, inną
    kolejnością i innym sufitem tokenów — dokładnie ten sam błąd, który #86
    naprawił wewnątrz RunSpecu.

    Teraz `runspec.build_runspec`, `runner` i `autobench` wołają TĘ SAMĄ
    funkcję. `models` jest wyłączone (zawiera `api_key`); wartości niebędące
    skalarami są pomijane, a klucze sortowane, żeby hash i porównanie były
    deterministyczne. `ekstra` dokłada fakty wyliczone w momencie wywołania
    (np. `cs_compile`), których nie ma w obiekcie `Settings`.
    """
    out: dict[str, Any] = {}
    try:
        pola = dataclasses.fields(settings)
    except TypeError:
        pola = ()
    for f in pola:
        if f.name == "models":
            continue
        wartosc = getattr(settings, f.name, None)
        if f.name == "reasoning_effort" and wartosc is None:
            continue  # Brak nadpisania zachowuje tożsamość starszych RunSpeców.
        if isinstance(wartosc, (str, int, float, bool, type(None))):
            out[f.name] = wartosc
    for k, v in ekstra.items():
        if isinstance(v, (str, int, float, bool, type(None))):
            out[k] = v
    budget = REASONING_BUDGETS.get(out.get("reasoning_effort"), 0)
    if budget:
        out["reasoning_budget_tokens"] = budget
    # Tryb wykonania wpływa na porównywalność wyników. Zamrażamy go w tym
    # samym snapshotcie dla RunSpecu, meta, merge i resume; nie przechowujemy
    # sekretów ani całego środowiska procesu.
    from .sandbox import exec_policy
    policy = exec_policy()
    out["execution_mode"] = policy["mode"]
    out["unsafe_override"] = bool(policy["unsafe_override"])
    # v3: protokół dwukanałowy i brak kalibracji MUSZĄ wejść do spec_id.
    # Bez tego przebieg P0 i P1 miałyby identyczny zamrożony plan.
    from .v3.config import SELF_GRADE_ANSWER_TOKENS, SELF_GRADE_DEFAULT_REASONING_BUDGET, v3_status
    st = v3_status()
    out["v3_protocol"] = st["protocol"]
    out["v3_interface_version"] = st["interface_version"]
    out["v3_calibration_status"] = st["calibration_status"]
    out["v3_self_grade_protocol"] = "masked-v2"
    if st["self_grade_enabled"]:
        limits = completion_limits(
            SELF_GRADE_ANSWER_TOKENS, out.get("reasoning_effort"),
            default_reasoning_budget_tokens=SELF_GRADE_DEFAULT_REASONING_BUDGET,
        )
        out["v3_self_grade_max_tokens"] = limits["max_tokens"]
        out["v3_self_grade_reasoning_budget_tokens"] = limits.get("reasoning_budget_tokens", 0)
    # A7: te progi są założeniami; muszą być odtwarzalne wraz z RunSpec.
    from .v3.calibration import gate_thresholds_snapshot
    for name, value in gate_thresholds_snapshot().items():
        out[f"v3_gate_{name}"] = value
    # A10: ta polityka opisuje zamiar, nie potwierdza rzeczywistego erase.
    concurrency = max(1, int(out.get("concurrency") or 1))
    out["v3_parallel_policy"] = (
        "v3_disabled" if not st["two_channel_enabled"] else
        "client_only_no_global_reset" if concurrency > 1 else
        "attempt_server_reset_not_guaranteed")
    return dict(sorted(out.items()))


class ConfigError(ValueError):
    pass


def _wczytaj_yaml(path: str):
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return yaml.safe_load(fh)
    except (OSError, UnicodeError, yaml.YAMLError) as exc:
        raise ConfigError(f"{path}: nie mogę wczytać YAML: {exc}") from exc


def load_models(path: str = DEFAULT_MODELS_PATH) -> list[ModelConfig]:
    if not os.path.exists(path):
        raise ConfigError(f"Nie znaleziono pliku z modelami: {path}")
    raw = _wczytaj_yaml(path)
    if raw is None:
        raw = {}
    if not isinstance(raw, dict):
        raise ConfigError(f"{path}: plik modeli ma być mapą z listą 'models', jest {type(raw).__name__}")
    entries = raw.get("models") or []
    if not isinstance(entries, list) or not entries:
        raise ConfigError("W pliku models.yaml brak listy 'models:' z co najmniej jednym modelem.")
    models: list[ModelConfig] = []
    seen: set[str] = set()
    for i, item in enumerate(entries):
        if isinstance(item, str):
            item = {"name": item}
        if not isinstance(item, dict) or not item.get("name"):
            raise ConfigError(f"Model #{i + 1} nie ma pola 'name'.")
        name = str(item["name"]).strip()
        if name in seen:
            raise ConfigError(f"Zduplikowana nazwa modelu: {name}")
        seen.add(name)
        known = {
            k: item[k]
            for k in ("base_url", "api_key", "model_id", "skip_quality", "skip_swe", "source", "file", "server_args")
            if k in item
        }
        # TYPY POL. Wada #30 (zmierzona): `base_url: 8080` (bez `http://`, bez
        # cudzyslowow) to w YAML-u LICZBA. `dry-run` pokazywal plan i konczyl
        # rc=0, a prawdziwy przebieg padal `AttributeError: 'int' object has no
        # attribute 'rstrip'` przy budowie klienta — komunikat nie wspominal
        # o models.yaml. `skip_quality: 'tak'`/`'false'` to PRAWDA (niepusty
        # string), wiec model z `'false'` byl po cichu POMIJANY w obu warstwach.
        if "base_url" in known:
            url = known["base_url"]
            if isinstance(url, int) and not isinstance(url, bool):
                known["base_url"] = f"http://127.0.0.1:{url}"      # port bez schematu
            elif not isinstance(url, str) or not url.strip():
                raise ConfigError(f"Model #{i + 1} ({name!r}): 'base_url' ma byc adresem "
                                  f"tekstowym, jest {url!r}")
            elif not url.startswith(("http://", "https://")):
                raise ConfigError(f"Model #{i + 1} ({name!r}): 'base_url' musi zaczynac sie "
                                  f"od http:// lub https://, jest {url!r}")
            else:
                known["base_url"] = url.strip()
        for flaga in ("skip_quality", "skip_swe"):
            if flaga in known and not isinstance(known[flaga], bool):
                # `'false'`/`'nie'` to NIE falsz w Pythonie — niepusty string.
                # Zamiast zgadywac intencje: wymagamy prawdziwego bool.
                raise ConfigError(f"Model #{i + 1} ({name!r}): '{flaga}' ma byc true/false, "
                                  f"jest {known[flaga]!r}")
        for pole in ("api_key", "model_id", "source", "file", "server_args"):
            if pole in known and known[pole] is not None and not isinstance(known[pole], str):
                raise ConfigError(f"Model #{i + 1} ({name!r}): '{pole}' ma byc tekstem, "
                                  f"jest {known[pole]!r}")
        extra = {k: v for k, v in item.items() if k not in known and k != "name"}
        models.append(ModelConfig(name=name, **known, extra=extra))
    return models


# Pola liczbowe `Settings` i ich typ — z tolerancja na zapis tekstowy,
# bo YAML wczytuje `timeout_s: 900` jako int, ale `timeout_s: "900"` jako STRING.
_INT_POLA = ("timeout_s", "seed", "shuffle_seed", "max_tokens_quality", "answer_chars", "concurrency",
             "swe_budget_steps", "swe_test_timeout_s", "max_tokens_cap",
             "sandbox_timeout_s", "sandbox_memory_mb")
_FLOAT_POLA = ("temperature",)
# Pola, ktore moga byc None (seed=None = losowy, shuffle_seed=None = brak).
_DOPUSZCZA_NONE = ("seed", "shuffle_seed", "reasoning_effort")
_MINIMA = {"timeout_s": 1, "max_tokens_quality": 1, "answer_chars": 1, "concurrency": 1,
           "swe_budget_steps": 1, "swe_test_timeout_s": 1, "max_tokens_cap": 1,
           "sandbox_timeout_s": 1, "sandbox_memory_mb": 1}


def _koercja(klucz: str, wartosc, zrodlo: str):
    """Rzutuje wartosc z pliku YAML na typ pola; zly typ = ConfigError z nazwa klucza.

    Wada #29 (zmierzona): `settings.yaml` z `timeout_s: 'abc'` bylo przyjmowane BEZ
    SLOWA (YAML daje tekst, `setattr` go nie sprawdza). Cały przebieg padal potem
    na `rozgrzewka nieudana: Timeout value connect was abc, but it must be an int,
    float or None` — z `rc=0` i bez zadnej wzmianki, ze chodzi o konfiguracje.
    `max_tokens_quality: -5` przechodzilo i po cichu obcinalo kazda odpowiedz
    do zera (`min(base, -5)`).
    """
    if wartosc is None:
        if klucz in _DOPUSZCZA_NONE:
            return None
        raise ConfigError(f"{zrodlo}: '{klucz}' nie moze byc puste")
    if klucz == "reasoning_effort":
        if wartosc not in REASONING_EFFORTS:
            opcje = ", ".join(REASONING_EFFORTS)
            raise ConfigError(f"{zrodlo}: '{klucz}' wymaga null lub jednej z wartości: "
                              f"{opcje}; jest {wartosc!r}")
        return wartosc
    if klucz in ("shuffle", "reset_context_per_task", "continue_on_errors"):
        if type(wartosc) is not bool:
            raise ConfigError(f"{zrodlo}: '{klucz}' wymaga true/false, jest {wartosc!r}")
        return wartosc
    if klucz in _INT_POLA or klucz in _FLOAT_POLA:
        if isinstance(wartosc, bool):        # bool jest podtypem int — lapiemy wprost
            raise ConfigError(f"{zrodlo}: '{klucz}' ma byc liczba, jest {wartosc!r}")
        if (klucz in _INT_POLA and isinstance(wartosc, float)
                and (not math.isfinite(wartosc) or not wartosc.is_integer())):
            raise ConfigError(f"{zrodlo}: '{klucz}' ma byc liczba całkowita, jest {wartosc!r}")
        try:
            wynik = int(wartosc) if klucz in _INT_POLA else float(wartosc)
        except (TypeError, ValueError, OverflowError):
            oczekiwany = "całkowita" if klucz in _INT_POLA else "liczba"
            raise ConfigError(f"{zrodlo}: '{klucz}' ma byc liczba {oczekiwany}, "
                              f"jest {wartosc!r}") from None
        if isinstance(wynik, float) and not math.isfinite(wynik):
            raise ConfigError(f"{zrodlo}: '{klucz}' wymaga skonczonej liczby, jest {wartosc!r}")
        if klucz in _MINIMA and wynik < _MINIMA[klucz]:
            raise ConfigError(f"{zrodlo}: '{klucz}' musi byc >= {_MINIMA[klucz]}, "
                              f"jest {wynik}")
        return wynik
    if klucz in ("results_dir", "models_file") and not isinstance(wartosc, str):
        raise ConfigError(f"{zrodlo}: '{klucz}' ma byc tekstem (sciezka), jest {wartosc!r}")
    return wartosc


def load_settings(path: str | None = None) -> Settings:
    """Settings z opcjonalnego pliku YAML + zmienne srodowiskowe."""
    settings = Settings()
    if path and os.path.exists(path):
        raw = _wczytaj_yaml(path)
        # Pusty dokument/null zachowuje dawne znaczenie, ale pozostałe
        # falsy wartości (false, 0, '', []) nie są mapą ustawień.
        if raw is None:
            raw = {}
        if not isinstance(raw, dict):
            raise ConfigError(f"{path}: plik ustawien ma byc mapa klucz: wartosc, "
                              f"jest {type(raw).__name__}")
        pola_settings = {pole.name for pole in dataclasses.fields(Settings)}
        for key, value in raw.items():
            if not isinstance(key, str):
                raise ConfigError(f"{path}: klucz ustawienia musi być tekstem, jest {type(key).__name__}")
            if key.startswith("__"):
                raise ConfigError(f"{path}: niedozwolony zarezerwowany klucz ustawień {key!r}")
            # Nie nadpisuj atrybutów innych niż zadeklarowane pola dataclass.
            # Nieznane tekstowe klucze nadal pomijamy dla zgodności.
            if key in pola_settings:
                setattr(settings, key, _koercja(key, value, path))
    env_map = {
        "BENCH_TIMEOUT": "timeout_s",
        "BENCH_TEMPERATURE": "temperature",
        "BENCH_SEED": "seed",
        "BENCH_MAX_TOKENS": "max_tokens_quality",
        "BENCH_ANSWER_CHARS": "answer_chars",
        "BENCH_RESULTS_DIR": "results_dir",
        "BENCH_SWE_STEPS": "swe_budget_steps",
        "BENCH_SWE_TEST_TIMEOUT": "swe_test_timeout_s",
    }
    for env_name, attr in env_map.items():
        if os.environ.get(env_name):
            # Te same ograniczenia co w YAML, a nie sama konwersja typu.
            setattr(settings, attr, _koercja(attr, os.environ[env_name], env_name))
    return settings
