# -*- coding: utf-8 -*-
"""Modul wspolny: domeny bez toolchaina wymagaja tagu `statyczna`.

Importowany przez buduj_v.py i buduj_u.py, zeby tag byl odtwarzalny przy kazdej
przebudowie (raz juz zniknal po regeneracji i wywalil dwa testy).
"""

STATYCZNE = frozenset({
    "powershell", "windbg", "winforms", "wpf", "wcf", "azure", "gcp", "grpc",
    "olap", "hurtownia", "ml", "nuget", "soap", "webforms", "mvvm", "powerbi",
    "vbnet", "nhibernate", "orm", "entityframework", "android", "androidsdk",
    "docker", "kubernetes",
})


def tagi(domena: str) -> list[str]:
    """Zwraca liste tagow dla zadania w danej domenie."""
    return ["statyczna"] if domena in STATYCZNE else []
