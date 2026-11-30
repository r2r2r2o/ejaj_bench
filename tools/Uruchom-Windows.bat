@echo off
setlocal EnableExtensions
chcp 65001 >nul 2>&1

REM ============================================================================
REM  Uruchom-Windows.bat — przygotowuje narzedzia i sprawdza izolacje benchmarku
REM
REM  Ten plik jest CIEKA OTOCZKA. Cala logika pobierania jest w Pythonie:
REM      tools\przygotuj_narzedzia.py
REM  Powod: tam da sie ja PRZETESTOWAC (pytest). Wczesniej istnialy DWIE niezalezne
REM  implementacje i wersja .bat miala cztery bledy naraz (podwojne pobieranie
REM  260 MB, zepsuty potok do PowerShell, adres Node.js z pusta wersja -> 404
REM  oraz "^&^&" rozwijane przez cmd). Opis: docs/przewodnik.md, sekcja 12.6.
REM
REM  Uzycie:
REM      Uruchom-Windows.bat                     przygotuj wszystkie dostepne narzedzia
REM      Uruchom-Windows.bat --tylko mingw       tylko C i C++
REM      Uruchom-Windows.bat --tylko node        tylko Node.js
REM      Uruchom-Windows.bat --tylko pglite      tylko PostgreSQL
REM      Uruchom-Windows.bat --sprawdz           tylko pokaz stan, nic nie pobieraj
REM
REM  Wymaga: Windows 10/11 x64 oraz Python 3.13+ (ten sam, ktorym uruchamiasz
REM  benchmark). Nie wymaga uprawnien administratora.
REM ============================================================================

set "ROOT=%~dp0.."
set "PY="

REM ── znajdz dzialajacy interpreter (pomijamy zaslepke Microsoft Store) ───────
for %%C in ("python" "python3" "py -3.13" "py -3") do (
    if not defined PY (
        %%~C -c "import sys; sys.exit(sys.version_info < (3, 13))" >nul 2>&1
        if not errorlevel 1 set "PY=%%~C"
    )
)

if not defined PY (
    echo.
    echo BLAD: nie znalazlem dzialajacego Pythona 3.13 lub nowszego.
    echo   1^) Zainstaluj Python 3.13+ z https://www.python.org/downloads/windows/
    echo   2^) Zaznacz "Add python.exe to PATH" podczas instalacji
    echo   3^) Zamknij i otworz terminal ponownie
    echo.
    echo Zaslepka Microsoft Store odpowiada na "python" komunikatem
    echo "Python was not found" - to nie jest Python. Uruchom tools\szukaj_python.bat.
    exit /b 1
)

REM ── przekaz argumenty, z wyjatkiem wlasnego przelacznika ────────────────────
set "ARGI="
:argumenty
if "%~1"=="" goto po_argumentach
if /i not "%~1"=="--tylko-narzedzia" set "ARGI=%ARGI% %1"
shift
goto argumenty
:po_argumentach

echo ============================================================
echo  Przygotowanie narzedzi i sprawdzenie izolacji
echo ============================================================
echo  Python: %PY%
echo  Katalog: %ROOT%\tools
echo.

REM UTF-8: polskie znaki w sciezce (np. W:\bench\projekty_łódź) i w komunikatach.
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"

pushd "%ROOT%" >nul
%PY% "tools\przygotuj_narzedzia.py"%ARGI%
set "KOD=%ERRORLEVEL%"
popd >nul

echo.
if "%KOD%"=="0" (
    echo Sprawdz stan powyzej. Diagnostyka benchmarku: %PY% -m localbench sandbox
) else (
    echo [uwaga] Brakuje narzedzi lub zweryfikowanej izolacji. Szczegoly wyzej.
)
exit /b %KOD%
