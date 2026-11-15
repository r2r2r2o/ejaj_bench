"""Narzędzia pomocnicze localbench (bramki, audyty, mock-serwery).

Nie są częścią instalowanego pakietu `localbench` — `pyproject.toml` pakuje
tylko `localbench*`. Testy importują stąd (`from tools.audit_answers import
...`) przy uruchomieniu z katalogu głównego repo. Jawny `__init__.py` zamiast
implicit namespace package: CI ma działać identycznie niezależnie od wersji
Pythona i sposobu instalacji.

Mapa plików: `tools/README.md`.
"""
