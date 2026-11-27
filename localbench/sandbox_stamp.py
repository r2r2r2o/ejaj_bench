"""Jawny ``sandbox_status`` w każdym raporcie (#10, P2).

Ocena zewnętrzna zaproponowała dwie drogi do wspólnego mianownika dla
przebiegów z różnych maszyn:

    „Konteneryzacja piaskownicy (powtarzalny kernel/flagi) albo jawny
     sandbox_status w każdym raporcie, żeby przebiegi z różnych maszyn
     miały ten sam mianownik.”

Wybieramy DRUGĄ (bez twardej zależności od Dockera): każdy plik wynikowy
(``bench-*.json``, ``latest.json``, ``checkpoint-*.json``, ``scalony.json``,
podsumowanie warstwy ``quality``) oraz każdy raport Markdown
(``raport-*.md``, ``szczegoly-*.md``, ``scalony.md``) niesie
``meta.sandbox_status`` — realny, zweryfikowany obraz izolacji z
``sandbox.sandbox_status()`` PLUS wersja jądra / architektura / system.

Do tego krótki, stabilny ``status_id`` (skrót pól wpływających na izolację
i kernel). Dwa przebiegi z różnych maszyn albo różnych trybów wykonania mają
RÓŻNY ``status_id``, więc:

* raport zawsze mówi, w jakich warunkach powstały liczby,
* ``merge`` odmawia (fail-closed, ``--allow-mixed``) zestawienia w jednej
  tabeli jakości pomiarów z różną piaskownicą,
* ``resume`` ostrzega, gdy łatka pochodzi z innej piaskownicy,
* pliki sprzed #10 są oznaczone jako „brak statusu”, a nie fałszywie
  opisane statusem maszyny, na której akurat wygenerowano raport.

WARSTWA JEST CZYSTA PRZY RENDEROWANIU. ``sandbox_status_lines()`` czyta
wyłącznie ``meta`` i NIGDY nie uruchamia sondy izolacji — wygenerowanie
raportu z cudzego pliku nie może zmienić ani zawyżyć statusu maszyny.
"""
from __future__ import annotations

import hashlib
import json
import platform
from typing import Any

SANDBOX_STATUS_SCHEMA = 1

# Pola, które realnie wyznaczają „mianownik": kernel/architektura +
# zweryfikowane możliwości izolacji + jedna polityka wykonania.
# `honest_note` (wolny tekst) NIE wchodzi do skrótu — zmiana opisu nie może
# udawać innej maszyny. `unsafe_override` wchodzi: tryb unsafe to inne
# warunki bezpieczeństwa, choć samo jądro jest to samo.
ID_POLA: tuple[str, ...] = (
    "os", "arch", "kernel",
    "os_isolation", "memory_limit", "fs_isolation", "network_isolation",
    "isolated_python", "clean_env", "tmpdir_cwd", "git_allowlist",
    "host_security", "host_sentinel_verified", "exec_allowed", "exec_mode",
    "unsafe_override",
)


def _status_id(status: dict) -> str:
    rdzen = {k: status.get(k) for k in ID_POLA}
    kanoniczny = json.dumps(rdzen, sort_keys=True, ensure_ascii=False, default=str)
    return "sbx-" + hashlib.sha256(kanoniczny.encode("utf-8")).hexdigest()[:16]


def sandbox_stamp() -> dict:
    """Status TEJ maszyny w chwili pomiaru. Nigdy nie rzuca wyjątkiem.

    Sonda izolacji (``host_isolation``) jest cache'owana w ``sandbox.py``,
    więc w trakcie przebiegu jakości to tylko odczyt + skrót; jedynie
    pierwsze wywołanie może raz uruchomić workera (≤ 25 s na maszynach bez
    netns). Awarie sondy NIE mogą wywalić zapisu wyniku — wtedy ``available``
    jest ``False`` i raport pokazuje jawne ostrzeżenie.
    """
    status: dict[str, Any] = {
        "schema": SANDBOX_STATUS_SCHEMA,
        "os": platform.system(),
        "arch": platform.machine(),
        "kernel": platform.release(),
        "kernel_version": platform.version(),
        "platform": platform.platform(),
        "available": False,
    }
    try:
        from .sandbox import sandbox_status
        status.update(sandbox_status())
        status["available"] = True
    except Exception as exc:      # sonda nie może wywalić zapisu wyniku
        status["error"] = f"{type(exc).__name__}: {exc}"[:200]
        status["exec_mode"] = "unknown"
        status["exec_allowed"] = False
        status["host_security"] = False
        status["honest_note"] = "nie udało się odczytać statusu piaskownicy"
    status["status_id"] = _status_id(status)
    return status


def ensure_sandbox_status(meta: dict) -> dict:
    """Dopisz status do ``meta`` ŚWIEŻEGO przebiegu, jeśli go nie ma.

    NIE nadpisuje istniejącego wpisu: ``resume``/``merge`` zachowują status
    z plików źródłowych zamiast podszywać się pod maszynę, na której
    akurat wygenerowano raport.
    """
    if not isinstance(meta, dict):
        return meta
    if not isinstance(meta.get("sandbox_status"), dict):
        meta["sandbox_status"] = sandbox_stamp()
    return meta


def status_id(meta: Any) -> str | None:
    """Stabilny identyfikator warunków izolacji jednego ``meta``.

    ``None`` = plik starszego formatu albo scalenie różnych warunków;
    ``merge`` traktuje taki brak NEUTRALNIE (kompatybilność wsteczna).
    """
    if not isinstance(meta, dict):
        return None
    st = meta.get("sandbox_status")
    if not isinstance(st, dict):
        return None
    sid = st.get("status_id")
    if isinstance(sid, str) and sid and not (st.get("divergent") or st.get("unknown")):
        return sid
    return None


def status_id_z_dokumentu(doc: Any) -> str | None:
    """Szuka ``status_id`` w dowolnym kształcie pliku (wynik / checkpoint).

    Kolejność: ``meta``, wierzch dokumentu (checkpoint), ``models[].quality``.
    """
    if not isinstance(doc, dict):
        return None
    sid = status_id(doc.get("meta"))
    if sid:
        return sid
    sid = status_id({"sandbox_status": doc.get("sandbox_status")})
    if sid:
        return sid
    for m in doc.get("models") or []:
        if isinstance(m, dict):
            q = m.get("quality")
            if isinstance(q, dict):
                sid = status_id({"sandbox_status": q.get("sandbox_status")})
                if sid:
                    return sid
    return None


def scal_statusy(metadane: list[dict]) -> dict:
    """Łączy statusy z wielu plików źródłowych (``merge`` / ``resume``).

    * jeden wspólny ``status_id`` i żaden plik bez statusu → ten sam status,
    * różne ``status_id`` lub część plików bez statusu → jawnie ``divergent``,
    * żaden plik nie ma statusu → jawnie ``unknown`` (starszy format).

    NIGDY nie podstawia statusu bieżącej maszyny pod cudze pomiary.
    """
    zrodla = [m for m in metadane if isinstance(m, dict)]
    ids: dict[str, dict] = {}
    brak = 0
    for m in zrodla:
        st = m.get("sandbox_status")
        if (isinstance(st, dict) and isinstance(st.get("status_id"), str)
                and st.get("status_id") and not (st.get("divergent") or st.get("unknown"))):
            ids.setdefault(st["status_id"], st)
        else:
            brak += 1
    if len(ids) == 1 and brak == 0:
        return dict(next(iter(ids.values())))
    if not ids:
        return {
            "schema": SANDBOX_STATUS_SCHEMA,
            "status_id": None, "available": False, "unknown": True,
            "sources": len(zrodla),
            "honest_note": ("brak statusu piaskownicy w plikach źródłowych "
                            "(starszy format) — wspólny mianownik nieudowodniony"),
        }
    return {
        "schema": SANDBOX_STATUS_SCHEMA,
        "status_id": None, "available": False, "divergent": True,
        "sources": len(zrodla),
        "variants": len(ids),
        "missing": brak,
        "status_ids": sorted(ids),
        "honest_note": ("scalone przebiegi pochodzą z RÓŻNYCH warunków izolacji "
                        "lub część plików nie ma statusu — wyniki NIE mają "
                        "wspólnego mianownika"),
    }


def sandbox_status_lines(meta: Any) -> list[str]:
    """Linie Markdown do obu raportów. CZYSTE: czyta tylko ``meta``.

    Zawsze zwraca co najmniej jedną linię — „brak statusu" też jest jawną
    informacją, dokładnie jak „brak wersji zestawu pytań" wyżej w raporcie.
    """
    st = meta.get("sandbox_status") if isinstance(meta, dict) else None
    if not isinstance(st, dict):
        return ["**Status piaskownicy:** ⚠️ **brak** — wynik ze starszego formatu, "
                "warunki izolacji nieudokumentowane; nie porównuj go z innymi "
                "przebiegami bez weryfikacji  ", ""]
    if st.get("divergent"):
        return [f"**⚠️ Status piaskownicy:** RÓŻNE warunki izolacji w scalonych "
                f"plikach ({st.get('variants', '?')} wariantów, "
                f"{st.get('missing', '?')} bez statusu z {st.get('sources', '?')}) "
                f"— wyniki nie mają wspólnego mianownika  ",
                f"> {st.get('honest_note', '')}  ", ""]
    if st.get("unknown") or not st.get("status_id"):
        return [f"**⚠️ Status piaskownicy:** nieznany — "
                f"{st.get('honest_note') or st.get('error') or 'brak danych'}  ", ""]
    if not st.get("available", True):
        return [f"**⚠️ Status piaskownicy:** odczyt nieudany "
                f"(`{st.get('status_id')}`) — {st.get('error') or 'brak sondy izolacji'}  ", ""]
    tryb = st.get("exec_mode", "?")
    hs = bool(st.get("host_security"))
    netns = bool(st.get("network_isolation"))
    linie = [
        f"**Status piaskownicy:** `{st.get('status_id')}` · tryb `{tryb}` · "
        f"izolacja hosta {'TAK' if hs else 'NIE'} · netns {'TAK' if netns else 'NIE'} · "
        f"jądro `{st.get('kernel', '?')}` ({st.get('os', '?')}/{st.get('arch', '?')})  ",
    ]
    if (tryb == "unsafe" or st.get("unsafe_override") or not hs
            or not st.get("exec_allowed", True)):
        note = st.get("honest_note") or "brak pełnej, zweryfikowanej izolacji hosta"
        linie.append("> **⚠️ Uwaga:** " + note +
                     " — te warunki NIE są bezpiecznym, powtarzalnym mianownikiem.  ")
    linie.append("")
    return linie
