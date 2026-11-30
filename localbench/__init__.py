"""localbench - benchmark lokalnych modeli LLM uruchomionych na llama-server (llama.cpp).

Warstwy pomiaru:
  * speed   - prefill / decode tok/s, TTFT (z serwerowych `timings`)
  * quality - 16 krotkich zadan z automatycznym sprawdzaniem (takze uruchamianie kodu)
  * swe     - mini-SWE: agent dostaje repozytorium i musi naprawic kod tak, by przeszly ukryte testy
"""

import sys

if sys.version_info < (3, 13):
    raise RuntimeError("localbench wymaga Pythona 3.13 lub nowszego")

__version__ = "1.0.0"
