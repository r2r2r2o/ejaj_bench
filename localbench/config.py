"""Modele ladowane z pliku YAML."""
from __future__ import annotations

import os
import dataclasses
from dataclasses import dataclass, field
from typing import Any

import yaml


DEFAULT_MODELS_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "models.yaml")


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
    # izolacja kontekstu: każde zadanie zaczyna się od zera (bez historii i cache promptu)
    reset_context_per_task: bool = True
    continue_on_errors: bool = False
    # TWARDY sufit na `max_tokens` pojedynczego zadania. Musi być >= najwyższego
    # limitu w rejestrze, inaczej zadania z wyższym `max_tokens` są po cichu
    # obcinane: przy 1024 aż 286 zadań (mediana 1150) nie mogło wykorzystać
    # własnego limitu, a ich odpowiedzi urywały się w połowie uzasadnienia.
    # `max_tokens_quality` (2304) to limit GLOBALNY przebiegu — tu chodzi o sufit
    # pojedynczego zadania, więc trzymamy go powyżej najwyższego limitu z rejestru.
    max_tokens_cap: int = 2400
    # piaskownica: limity dla kodu z odpowiedzi modelu
    sandbox_timeout_s: int = 60
    sandbox_memory_mb: int = 1024
    models: list[ModelConfig] = field(default_factory=list)


def settings_snapshot(settings, **ekstra) -> dict[str, Any]:
    """(#89, P1) JEDYNY, PEŁNY obraz EFEKTYWNYCH ustawień przebiegu.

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
        if isinstance(wartosc, (str, int, float, bool, type(None))):
            out[f.name] = wartosc
    for k, v in ekstra.items():
        if isinstance(v, (str, int, float, bool, type(None))):
            out[k] = v
    # Tryb wykonania wpływa na porównywalność wyników. Zamrażamy go w tym
    # samym snapshotcie dla RunSpecu, meta, merge i resume; nie przechowujemy
    # sekretów ani całego środowiska procesu.
    from .sandbox import exec_policy
    policy = exec_policy()
    out["execution_mode"] = policy["mode"]
    out["unsafe_override"] = bool(policy["unsafe_override"])
    return dict(sorted(out.items()))


class ConfigError(ValueError):
    pass


def load_models(path: str = DEFAULT_MODELS_PATH) -> list[ModelConfig]:
    if not os.path.exists(path):
        raise ConfigError(f"Nie znaleziono pliku z modelami: {path}")
    with open(path, "r", encoding="utf-8") as fh:
        raw = yaml.safe_load(fh) or {}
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
_INT_POLA = ("timeout_s", "seed", "max_tokens_quality", "answer_chars", "concurrency",
             "swe_budget_steps", "swe_test_timeout_s", "max_tokens_cap",
             "sandbox_timeout_s", "sandbox_memory_mb")
_FLOAT_POLA = ("temperature",)
# Pola, ktore moga byc None (seed=None = losowy, shuffle_seed=None = brak).
_DOPUSZCZA_NONE = ("seed", "shuffle_seed")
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
    if klucz in _INT_POLA or klucz in _FLOAT_POLA:
        if isinstance(wartosc, bool):        # bool jest podtypem int — lapiemy wprost
            raise ConfigError(f"{zrodlo}: '{klucz}' ma byc liczba, jest {wartosc!r}")
        try:
            wynik = int(wartosc) if klucz in _INT_POLA else float(wartosc)
        except (TypeError, ValueError):
            oczekiwany = "całkowita" if klucz in _INT_POLA else "liczba"
            raise ConfigError(f"{zrodlo}: '{klucz}' ma byc liczba {oczekiwany}, "
                              f"jest {wartosc!r}") from None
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
        with open(path, "r", encoding="utf-8") as fh:
            raw = yaml.safe_load(fh) or {}
        if not isinstance(raw, dict):
            raise ConfigError(f"{path}: plik ustawien ma byc mapa klucz: wartosc, "
                              f"jest {type(raw).__name__}")
        for key, value in raw.items():
            # `None` w YAML to `klucz:` bez wartosci. Dla wiekszosci pol to blad
            # (uzytkownik chcial ustawic, a nie ustawil); wyjatki — `seed`
            # i `shuffle_seed` — maja `None` jako sensowna wartosc.
            if hasattr(settings, key):
                setattr(settings, key, _koercja(key, value, path))
    env_map = {
        "BENCH_TIMEOUT": ("timeout_s", int),
        "BENCH_TEMPERATURE": ("temperature", float),
        "BENCH_SEED": ("seed", int),
        "BENCH_MAX_TOKENS": ("max_tokens_quality", int),
        "BENCH_ANSWER_CHARS": ("answer_chars", int),
        "BENCH_RESULTS_DIR": ("results_dir", str),
        "BENCH_SWE_STEPS": ("swe_budget_steps", int),
        "BENCH_SWE_TEST_TIMEOUT": ("swe_test_timeout_s", int),
    }
    for env_name, (attr, cast) in env_map.items():
        if os.environ.get(env_name):
            try:
                setattr(settings, attr, cast(os.environ[env_name]))
            except ValueError:
                raise ConfigError(f"Zmienna {env_name} ma niepoprawna wartosc: {os.environ[env_name]!r}")
    return settings
