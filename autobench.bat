@echo off
REM ==========================================================================
REM  Automatyczny benchmark wszystkich modeli z katalogu (Windows).
REM
REM  1) skanuje C:\Users\Archilmstudio\models i wszystkie podkatalogi,
REM  2) dla kazdego modelu uruchamia llama-server z podanymi flagami,
REM  3) robi pomiar szybkosci, 364 zadania jakosci (kod, debug, dane, C#, PL, EN) i mini-SWE,
REM  4) zamyka serwer i przechodzi do nastepnego modelu,
REM  5) na koncu sklada jeden raport: results\latest.md
REM
REM  Uzycie:
REM    autobench.bat                      - pelny przebieg
REM    autobench.bat --dry-run            - tylko pokaz plan (flagi dla kazdego modelu)
REM    autobench.bat --only Qwen3.6       - tylko modele z fragmentem nazwy
REM    autobench.bat --layers speed quality   - bez mini-SWE (najszybszy wariant)
REM ==========================================================================
setlocal enabledelayedexpansion

set MODELS_DIR=C:\Users\Archilmstudio\models
set BASE_ARGS=-ngl 99 -ncmoe 40 -fa 1 -b 4096 -ub 2048 -c 49152 -t 6

REM Jesli llama-server nie jest w PATH, odkomentuj i podaj pelna sciezke:
REM set LLAMA_SERVER=C:\Users\Archilmstudio\llama.cpp\build\bin\Release\llama-server.exe

set SERVER_ARG=
if defined LLAMA_SERVER set SERVER_ARG=--llama-server "!LLAMA_SERVER!"

set "PY="
for %%C in ("python" "python3" "py -3.13" "py -3") do (
    if "!PY!"=="" (
        %%~C -c "import sys; sys.exit(sys.version_info < (3, 13))" >nul 2>&1
        if !errorlevel! equ 0 set "PY=%%~C"
    )
)
if "!PY!"=="" (
    echo BLAD: wymagany Python 3.13 lub nowszy.
    exit /b 1
)
!PY! -m localbench autobench --models-dir "!MODELS_DIR!" !SERVER_ARG! --base-args "!BASE_ARGS!" --layers speed quality swe --output results --bench-args "--speed-runs 3" %*

endlocal
