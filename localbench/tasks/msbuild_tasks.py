"""MSBuild / .NET build system: csproj, targets, properties, dotnet CLI, NuGet."""
from __future__ import annotations

from . import Task, register
from ._ext import kw

_T: list[Task] = []


def fill() -> None:
    register(_T)


_T += [
    Task(key="msbuild-csproj", domain="msbuild", difficulty=1, lang="pl", title="MSBuild: minimalny csproj",
         prompt=("Napisz minimalny plik `.csproj` dla biblioteki .NET 9 z włączonym nullable i implicit usings. "
                 "Zwróć plik w ```xml."),
         max_tokens=400,
         evaluator=kw([("sdk", ["<sdk=", "microsoft.net.sdk"]), ("targetframework", ["targetframework", "net9.0"]),
                       ("nullable", ["nullable", "enable"]), ("implicit usings", ["implicitusings", "implicit usings"])]),
         expect='<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><TargetFramework>net9.0</TargetFramework>'
                '<Nullable>enable</Nullable><ImplicitUsings>enable</ImplicitUsings></PropertyGroup></Project>'),
    Task(key="msbuild-config", domain="msbuild", difficulty=2, lang="pl", title="MSBuild: konfiguracje i warunki",
         prompt=("W `.csproj` ustaw w konfiguracji Debug symbol `DEBUG` i `<Optimize>false</Optimize>`, a w Release "
                 "`<Optimize>true</Optimize>` i usuwanie plików PDB. Użyj `Condition=\"'$(Configuration)' == '...'\"`.\n"
                 "Zwróć plik w ```xml."),
         max_tokens=1050,
         evaluator=kw([("condition", ["condition"]), ("debug", ["'debug'", "\"debug\""]),
                       ("release", ["'release'", "\"release\""]), ("optimize", ["optimize"]),
                       ("pdb", ["debugtype", "pdb", "debugsymbols"])]),
         expect='<PropertyGroup Condition="\'$(Configuration)\' == \'Debug\'"><Optimize>false</Optimize>'
                '<DefineConstants>DEBUG</DefineConstants></PropertyGroup> oraz w Release <Optimize>true</Optimize>'
                '<DebugType>none</DebugType>'),
    Task(key="msbuild-target", domain="msbuild", difficulty=3, lang="pl", title="MSBuild: target i AfterTargets",
         prompt=("Napisz target `WypiszInfo`, który po zbudowaniu (`AfterTargets=\"Build\"`) wypisze wiadomość "
                 "z nazwą konfiguracji przez zadanie `Message` o ważności High. Zwróć plik w ```xml."),
         max_tokens=500,
         evaluator=kw([("target", ["<target"]), ("aftertargets", ["aftertargets", "build"]),
                       ("message", ["<message", "importance"]), ("konfiguracja", ["configuration"])]),
         expect='<Target Name="WypiszInfo" AfterTargets="Build"><Message Importance="high" '
                'Text="Konfiguracja: $(Configuration)" /></Target>'),
    Task(key="msbuild-dotnet-cli", domain="msbuild", difficulty=1, lang="pl", title="MSBuild: dotnet CLI",
         prompt=("Podaj polecenia `dotnet`: (1) nowa aplikacja konsolowa w katalogu `app`, (2) dodanie pakietu "
                 "`Newtonsoft.Json` w wersji 13.0.3, (3) build w Release, (4) uruchomienie testów. "
                 "Cztery linie w ```bash."),
         max_tokens=400,
         evaluator=kw([("new console", ["dotnet new console"]), ("add package", ["dotnet add", "package"]),
                       ("build release", ["dotnet build", "-c release", "--configuration release"]),
                       ("test", ["dotnet test"])]),
         expect="dotnet new console -o app ; dotnet add package Newtonsoft.Json --version 13.0.3 ; "
                "dotnet build -c Release ; dotnet test"),
    Task(key="msbuild-output", domain="msbuild", difficulty=2, lang="pl", title="MSBuild: OutputPath i RuntimeIdentifier",
         prompt=("Czym różni się `OutputPath` od `PublishDir`? Jak ustawić build pod `linux-x64` i self-contained? "
                 "Podaj właściwości (XML), które trzeba wpisać. Maksymalnie 4 zdania."),
         max_tokens=450,
         evaluator=kw([("outputpath", ["outputpath", "bin", "artefakt build"]),
                       ("publishdir", ["publishdir", "publish", "gotow"]),
                       ("rid", ["runtimeidentifier", "linux-x64"]),
                       ("selfcontained", ["selfcontained", "true"])]),
         expect="OutputPath to katalog wyników zwykłego builda (bin/.../), PublishDir to katalog gotowej aplikacji "
                "z `dotnet publish`. Dla linux-x64 self-contained: `<RuntimeIdentifier>linux-x64</RuntimeIdentifier>` "
                "i `<SelfContained>true</SelfContained>` w PropertyGroup."),
    Task(key="msbuild-pulapka-copy", domain="msbuild", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: plik danych nie trafia do output",
         prompt=("Plik `dane.json` jest w projekcie z `Copy To Output Directory = Do not copy`. Aplikacja działa "
                 "w Debug z IDE, a po `dotnet publish` rzuca FileNotFound. Dlaczego i jak naprawić (XML)? "
                 "Podaj 2 rozwiązania."),
         max_tokens=1150,
         evaluator=kw([("przyczyna", ["nie kopiuje", "nie trafia", "do not copy", "brak w output", "working directory",
                                      "nie jest kopiowan", "nie ma go w", "nie zostaje skopiowan"]),
                       ("copy always/preserve", ["copytooutputdirectory", "preservenewest", "always"]),
                       ("content/embedded", ["<content", "embeddedresource", "content include"])]),
         expect="Plik nie jest kopiowany do katalogu wyjściowego — w IDE działa, bo katalog roboczy to katalog "
                "projektu, a po publish go nie ma. Rozwiązania: `<None Update=\"dane.json\">` z "
                "`<CopyToOutputDirectory>PreserveNewest</CopyToOutputDirectory>`, albo `<EmbeddedResource>` "
                "(i czytanie z zasobów) / `<Content Include=... CopyToOutputDirectory=...>`."),
    Task(key="msbuild-directory-build", domain="msbuild", difficulty=3, lang="pl", title="MSBuild: Directory.Build.props",
         prompt=("Po co jest `Directory.Build.props` i jak działa dziedziczenie? Podaj przykład pliku, który ustawia "
                 "`LangVersion` i `TreatWarningsAsErrors` dla wszystkich projektów w repozytorium. Plik w ```xml."),
         max_tokens=1150,
         evaluator=kw([("hierarchia", ["wyższ", "wyzsz", "katalog", "dziedzicz", "parent", "nadrzędn", "nadrzedn"]),
                       ("langversion", ["langversion"]), ("warnings", ["treatwarningsaserrors"]),
                       ("nadpisywanie", ["nadpisa", "override", "można", "moze"])]),
         expect="Plik w katalogu głównym jest automatycznie importowany przez wszystkie projekty poniżej; "
                "można go nadpisać w projekcie (import jest wczesny). Przykład: `<Project><PropertyGroup>"
                "<LangVersion>latest</LangVersion><TreatWarningsAsErrors>true</TreatWarningsAsErrors>"
                "</PropertyGroup></Project>`."),
]
