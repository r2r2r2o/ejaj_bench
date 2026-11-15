"""PowerShell, WinDbg, .NET Framework (WinForms/WPF/WCF) — ocena statyczna.

ADNOTACJA: w tym środowisku nie ma `pwsh`, `windbg` ani `.NET Framework`, więc nie da się
tych odpowiedzi uruchomić. Ocena sprawdza obecność kluczowych elementów składni/konceptów.
Każde zadanie ma w `tags` znacznik "statyczna" i `expect` — walidator pilnuje, że wzorzec
dostaje 1.0, a audyt, że bełkot dostaje 0.

Aby podnieść zaufanie do tych zadań, uruchom je na maszynie z Windows:
`python -m localbench run --domain powershell windbg winforms wpf wcf`
"""
from __future__ import annotations

from ..static_eval import must_have
from . import Task, register

STATIC = ["statyczna"]


def fill() -> None:
    register([
        # ------------------------------------------------------- PowerShell
        Task(key="ps-podstawy", domain="powershell", difficulty=1, tags=STATIC,
             title="PowerShell: cmdlety i potoki (banalne)",
             prompt=("Czym jest cmdlet w PowerShell i jak działa potok (`|`)? Podaj przykład "
                     "polecenia, które wypisze 5 największych plików w katalogu."),
             max_tokens=700,
             evaluator=must_have([["cmdlet"], ["|", "potok", "pipeline"], ["get-childitem", "gci", "ls"]]),
             expect="Cmdlet to polecenie PowerShell (czasownik-rzeczownik, np. Get-ChildItem). Potok `|` "
                    "przekazuje obiekt wyjściowy do następnego polecenia, np. "
                    "`Get-ChildItem | Sort-Object Length -Descending | Select-Object -First 5`."),
        Task(key="ps-filtrowanie-obiektow", domain="powershell", difficulty=2, tags=STATIC,
             title="PowerShell: Where-Object",
             prompt=("Napisz polecenie PowerShell, które znajdzie procesy zużywające więcej niż 100 MB "
                     "pamięci i wypisze ich nazwę oraz wartość WorkingSet. Wyjaśnij, dlaczego "
                     "PowerShell porównuje obiekty, a nie tekst."),
             max_tokens=500,
             evaluator=must_have([["where-object", "?"], ["workingset"],
                                  ["obiekt", "object"]]),
             expect="`Get-Process | Where-Object { $_.WorkingSet -gt 100MB } | "
                    "Select-Object Name, WorkingSet`. PowerShell operuje na obiektach .NET, więc "
                    "`$_.WorkingSet` to liczba, a nie tekst do parsowania."),
        Task(key="ps-blad-terminating", domain="powershell", difficulty=3, tags=STATIC,
             title="PowerShell: błędy terminating vs non-terminating",
             prompt=("Wyjaśnij różnicę między błędem terminating i non-terminating w PowerShell. "
                     "Jak wymusić zatrzymanie skryptu na pierwszym błędzie?"),
             max_tokens=900,
             evaluator=must_have([["terminating"], ["non-terminating", "nonterminating"],
                                  ["erroractionpreference", "-ea", "stop", "try"]]),
             expect="Błąd terminating przerywa bieżący potok/skrypt, non-terminating tylko zgłasza "
                    "i leci dalej. Zatrzymanie wymusza `$ErrorActionPreference = 'Stop'` albo "
                    "`-ErrorAction Stop` / blok `try { } catch { }`."),
        Task(key="ps-pulapka-pojedyncze-cudzyslowy", domain="powershell", difficulty=3,
             tags=STATIC + ["edge"],
             title="Pułapka PowerShell: cudzysłowy pojedyncze vs podwójne",
             prompt=("Jaka jest różnica między `'$env:PATH'` a `\"$env:PATH\"` w PowerShell? "
                     "Który zapis rozwinie zmienną i dlaczego?"),
             max_tokens=400,
             evaluator=must_have([["podwojn", "double", "\"", "rozwij", "interpolacj"],
                                  ["pojedyncz", "single", "'", "literaln", "doslown"]]),
             expect="Podwójne cudzysłowy rozwijają zmienne i wyrażenia (`\"$env:PATH\"` daje wartość), "
                    "pojedyncze są literalne (`'$env:PATH'` to dosłownie ten tekst)."),
        Task(key="ps-parametry-obowiazkowe", domain="powershell", difficulty=2, tags=STATIC,
             title="PowerShell: parametry funkcji",
             prompt=("Napisz funkcję PowerShell `Pobierz-Plik` z obowiązkowym parametrem `-Sciezka` "
                     "i opcjonalnym `-Timeout` (domyślnie 30). Użyj atrybutu `[Parameter(Mandatory)]`."),
             max_tokens=900,
             evaluator=must_have([["function", "funkcja"], ["param"], ["mandatory"],
                                  ["sciezka"], ["timeout", "30"]]),
             expect="```powershell\nfunction Pobierz-Plik {\n  param(\n    "
                    "[Parameter(Mandatory=$true)][string]$Sciezka,\n    [int]$Timeout = 30\n  )\n}\n```"),

        # ----------------------------------------------------------- WinDbg
        Task(key="windbg-komendy", domain="windbg", difficulty=1, tags=STATIC,
             title="WinDbg: podstawowe komendy (banalne)",
             prompt=("Do czego służą komendy `!analyze -v`, `k` i `lm` w WinDbg? Odpowiedz krótko "
                     "przy każdej."),
             max_tokens=300,
             evaluator=must_have([["!analyze", "analyze -v"], ["k"], ["lm", "list modules", "moduly"]]),
             expect="`!analyze -v` — automatyczna analiza zrzutu (przyczyna crasha). `k` — stos "
                    "wywołań (call stack). `lm` — lista załadowanych modułów z adresami."),
        Task(key="windbg-callstack", domain="windbg", difficulty=2, tags=STATIC,
             title="WinDbg: czytanie stosu",
             prompt=("Jak odczytać stos wywołań w WinDbg i co oznacza brak symboli? Podaj komendę "
                     "do załadowania symboli z serwera Microsoftu."),
             max_tokens=500,
             evaluator=must_have([["k", "kb", "kv", "call stack", "stos"],
                                  ["sym", ".symfix", "symbol"], ["srv", "symbol server", "msdl"]]),
             expect="Stos: `k` / `kb` / `kv`. Brak symboli = adresy bez nazw funkcji. "
                    "`.symfix; .reload` ustawia serwer symboli Microsoftu "
                    "(`srv*C:\\symbols*https://msdl.microsoft.com/download/symbols`)."),
        Task(key="windbg-access-violation", domain="windbg", difficulty=3, tags=STATIC,
             title="WinDbg: analiza Access Violation",
             prompt=("Masz zrzut z `Access violation` (0xC0000005). Jakie komendy uruchomisz "
                     "po kolei i czego szukasz? Wspomnij o `!analyze -v`, `k` i sprawdzeniu "
                     "wskaźnika null."),
             max_tokens=1000,
             evaluator=must_have([["!analyze"], ["k", "stos", "call stack"],
                                  ["null", "0x0", "wskaźnik", "wskaznik"]]),
             expect="1) `!analyze -v` — typ wyjątku i podejrzany moduł. 2) `k` — stos w miejscu "
                    "błędu. 3) sprawdzenie rejestru/argumentu, który jest NULL (adres 0x0) — "
                    "najczęstsza przyczyna AV."),
        Task(key="windbg-pulapka-symbole", domain="windbg", difficulty=3,
             tags=STATIC + ["edge"],
             title="Pułapka WinDbg: brak symboli a debugowanie",
             prompt=("Dlaczego debugowanie bez poprawnych symboli (PDB) jest mylące? Co się dzieje "
                     "ze stosem i nazwami funkcji?"),
             max_tokens=700,
             evaluator=must_have([["pdb", "symbol"], ["stos", "call stack", "stack"],
                                  ["nazw", "adres", "funkcj"]]),
             expect="Bez PDB debugger pokazuje tylko adresy zamiast nazw funkcji, więc stos jest "
                    "nieczytelny, a `!analyze` może wskazać zły moduł. Trzeba ustawić ścieżkę "
                    "symboli i zrobić `.reload`."),

        # --------------------------------------------- .NET Framework: WinForms
        Task(key="winforms-zdarzenie-click", domain="winforms", difficulty=1, tags=STATIC,
             title="WinForms: obsługa kliknięcia (banalne)",
             prompt=("Jak w WinForms podpiąć zdarzenie `Click` przycisku do metody obsługi? "
                     "Pokaż kod C# (bez designera)."),
             max_tokens=900,
             evaluator=must_have([["click"], ["+="], ["eventhandler", "sender", "eventargs"]]),
             expect="`przycisk.Click += new EventHandler(Przycisk_Click);` a metoda: "
                    "`private void Przycisk_Click(object sender, EventArgs e) { ... }`. "
                    "Można też `+= (s, e) => {...}`."),
        Task(key="winforms-watki-ui", domain="winforms", difficulty=3, tags=STATIC,
             title="WinForms: aktualizacja UI z innego wątku",
             prompt=("Dlaczego aktualizacja kontrolki WinForms z innego wątku rzuca wyjątek? "
                     "Jak to poprawnie zrobić (`Invoke`/`BeginInvoke`)?"),
             max_tokens=900,
             evaluator=must_have([["invoke"], ["watek", "thread"], ["isrequireinvoke", "cross-thread", "krzyzow",
                                                                   "inny watek", "innego watku"]]),
             expect="Kontrolki mają powinowactwo wątku (UI thread). Z innego wątku trzeba "
                    "`kontrolka.Invoke(() => ...)` lub `BeginInvoke`, najlepiej po sprawdzeniu "
                    "`InvokeRequired`."),
        Task(key="winforms-modalny", domain="winforms", difficulty=2, tags=STATIC,
             title="WinForms: ShowDialog vs Show",
             prompt="Czym różni się `ShowDialog()` od `Show()` w WinForms?",
             max_tokens=450,
             evaluator=must_have([["showdialog", "modaln", "modal"], ["show", "niemodaln", "niemodal"]]),
             expect="`ShowDialog()` otwiera okno modalnie (blokuje okno nadrzędne, zwraca "
                    "`DialogResult`), `Show()` niemodalnie (nie blokuje)."),

        # ------------------------------------------------------- WPF
        Task(key="wpf-binding", domain="wpf", difficulty=2, tags=STATIC,
             title="WPF: dwukierunkowy binding",
             prompt=("Jak w WPF powiązać `TextBox.Text` z właściwością `Nazwa` we ViewModelu "
                     "dwukierunkowo? Pokaż XAML i wymień wymagany interfejs ViewModelu."),
             max_tokens=900,
             evaluator=must_have([["inotifypropertychanged"], ["binding"], ["twoway", "twoway", "mode"]]),
             expect="XAML: `<TextBox Text=\"{Binding Nazwa, Mode=TwoWay, UpdateSourceTrigger=PropertyChanged}\" />`, "
                    "a ViewModel implementuje `INotifyPropertyChanged` (i podnosi PropertyChanged)."),
        Task(key="wpf-datacontext", domain="wpf", difficulty=2, tags=STATIC,
             title="WPF: DataContext i dziedziczenie",
             prompt=("Czym jest `DataContext` w WPF i dlaczego jest dziedziczony przez drzewo "
                     "wizualne? Jak ustawić go na oknie?"),
             max_tokens=700,
             evaluator=must_have([["datacontext"], ["dziedzicz", "inherit", "drzewo", "tree"],
                                  ["this", "= ", "okno", "window"]]),
             expect="`DataContext` to źródło danych dla bindingów; jest dziedziczony w dół drzewa "
                    "wizualnego, więc ustawiony na oknie działa w dzieciach. Np. "
                    "`this.DataContext = new MainViewModel();` w konstruktorze okna."),
        Task(key="wpf-pulapka-mvvm-brak-powiadomien", domain="wpf", difficulty=3,
             tags=STATIC + ["edge"],
             title="Pułapka WPF: binding nie odświeża się",
             prompt=("WPF nie odświeża widoku po zmianie właściwości. Jaka jest najczęstsza "
                     "przyczyna i jak ją naprawić?"),
             max_tokens=700,
             evaluator=must_have([["inotifypropertychanged", "propertychanged"],
                                  ["powiadom", "notify", "raise", "onpropertychanged", "set"]],
                                 ),
             expect="ViewModel nie implementuje `INotifyPropertyChanged` albo nie podnosi "
                    "`PropertyChanged`. Naprawa: dziedziczenie z `INotifyPropertyChanged` i "
                    "`OnPropertyChanged(nameof(X))` w setterze."),

        # ------------------------------------------------------- WCF
        Task(key="wcf-kontrakt", domain="wcf", difficulty=2, tags=STATIC,
             title="WCF: kontrakt serwisu",
             prompt=("Jak zdefiniować kontrakt WCF? Pokaż interfejs z `[ServiceContract]` i "
                     "`[OperationContract]` oraz wyjaśnij rolę obu atrybutów."),
             max_tokens=900,
             evaluator=must_have([["servicecontract"], ["operationcontract"],
                                  ["interface", "interfejs"]]),
             expect="`[ServiceContract]` na interfejsie opisuje serwis, `[OperationContract]` na "
                    "metodach oznacza operacje wystawione klientom: "
                    "`[ServiceContract] public interface IUsluga { [OperationContract] int Dodaj(int a, int b); }`."),
        Task(key="wcf-bindingi", domain="wcf", difficulty=3, tags=STATIC,
             title="WCF: wybór bindingu",
             prompt=("Czym różnią się `basicHttpBinding`, `wsHttpBinding` i `netTcpBinding`? "
                     "Kiedy wybrać który?"),
             max_tokens=1000,
             evaluator=must_have([["basichttpbinding"], ["wshttpbinding"], ["nettcpbinding"],
                                  ["http", "tcp"]]),
             expect="`basicHttpBinding` — zgodność z ASMX/WS-I Basic Profile, SOAP 1.1, brak "
                    "zaawansowanego bezpieczeństwa. `wsHttpBinding` — WS-*, niezawodność i "
                    "bezpieczeństwo, SOAP 1.2. `netTcpBinding` — binarny po TCP, najszybszy, "
                    "tylko w sieci wewnętrznej."),
        Task(key="wcf-pulapka-timeout", domain="wcf", difficulty=3, tags=STATIC + ["edge"],
             title="Pułapka WCF: domyślne timeouty",
             prompt=("Klient WCF rzuca `TimeoutException` po ~1 minucie mimo sprawnego serwera. "
                     "Co jest przyczyną i jak zwiększyć limit?"),
             max_tokens=700,
             evaluator=must_have([["timeout"], ["sendtimeout", "receivetimeout",
                                               "openclose", "open", "close", "binding"]]),
             expect="Domyślne timeouty w bindingu (SendTimeout/ReceiveTimeout, 1 minuta) są za "
                    "krótkie. Zwiększ je w konfiguracji bindingu albo w kodzie "
                    "`binding.SendTimeout = TimeSpan.FromMinutes(5)`."),
    ])
