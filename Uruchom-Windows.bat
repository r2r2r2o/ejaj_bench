@echo off
REM ============================================================
REM  localbench na Windows - uruchamiacz
REM  Dwuklik albo: Uruchom-Windows.bat doctor
REM                Uruchom-Windows.bat run --layers quality
REM ============================================================
setlocal enabledelayedexpansion
cd /d "%~dp0"

REM 1. Znajdz dzialajacy interpreter (pomijamy zaslepke Microsoft Store,
REM    ktora odpowiada na "python" komunikatem "Python was not found")
set PY=
for %%C in ("python" "python3" "py -3.13" "py -3") do (
    if "!PY!"=="" (
        %%~C -c "import sys; sys.exit(sys.version_info < (3, 13))" >nul 2>&1
        if !errorlevel! equ 0 set "PY=%%~C"
    )
)

if "!PY!"=="" (
    echo.
    echo BLAD: nie znalazlem dzialajacego Pythona 3.13 lub nowszego.
    echo   1^) Zainstaluj Python 3.13+ z https://www.python.org/downloads/windows/
    echo   2^) Zaznacz "Add python.exe to PATH" podczas instalacji
    echo   3^) Zamknij i otworz terminal ponownie
    echo.
    echo Zaslepka Microsoft Store daje komunikat "Python was not found" - to nie jest Python.
    echo Uruchom tools\szukaj_python.bat, zeby zobaczyc co jest w systemie.
    exit /b 1
)

REM 2. Sprawdz, czy sa zainstalowane zaleznosci
!PY! -c "import requests, yaml" >nul 2>&1
if !errorlevel! neq 0 (
    echo Brakuje zaleznosci - instaluje: requests, PyYAML, pytest
    !PY! -m pip install -r requirements.txt
    if !errorlevel! neq 0 (
        echo BLAD instalacji. Sprobuj recznie: !PY! -m pip install -r requirements.txt
        exit /b 1
    )
)

REM 2b. Przelaczniki NARZEDZIOWE ida do tools\Uruchom-Windows.bat, ktory
REM     pobiera kompilatory C/C++, Node i PGlite do tools\ (bez admina).
if /i "%~1"=="--tylko-narzedzia" goto narzedzia
if /i "%~1"=="--narzedzia"      goto narzedzia

REM 3. Uruchom to, o co proszono (domyslnie: doctor)
if "%~1"=="" (
    echo Uzywam: !PY! -m localbench doctor --models-file models.lmstudio.yaml
    !PY! -m localbench doctor --models-file models.lmstudio.yaml
) else (
    echo Uzywam: !PY! -m localbench %*
    !PY! -m localbench %*
)
goto koniec

:narzedzia
echo Przekazuję do tools\Uruchom-Windows.bat (pobieranie C, C++, Node, PGlite)...
call "%~dp0tools\Uruchom-Windows.bat" --tylko-narzedzia
set "KOD=%ERRORLEVEL%"
endlocal
exit /b %KOD%

:koniec
endlocal
