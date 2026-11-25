"""Zadania dla dziedzin .NET/architektury/BI/mobilnych — ocena STATYCZNA.

Brak toolchaina: `dotnet`, Visual Studio, Power BI Desktop, Android SDK, docker/kubectl.
Każde zadanie ma tag `statyczna` i wzorzec, który przechodzi walidator i audyt.
"""
from __future__ import annotations

import re

from . import Task, register
from ..static_eval import must_have, reject_specific_claim
from ..util import _find_balanced


def _pbi_grand_total(text: str, reference: str = "") -> tuple[float, str]:
    grade = must_have(["calculate", ["kontekst filtru", "kontekst filtrow", "filter context"],
                       ["divide", "mianownik"]])
    score, detail = grade(text, reference)
    # Zmiana kontekstu musi wystąpić w CALCULATE, nie w luźnej wzmiance obok miary.
    body = text or ""
    calls = (_find_balanced(body[m.end() - 1:], "(", ")") or ""
             for m in re.finditer(r"(?i)\bCALCULATE\s*\(", body))
    if not any(re.search(r"(?i)[,;]\s*(?:ALL|REMOVEFILTERS)\s*\(", call) for call in calls):
        return min(score, 0.5), "brak ALL/REMOVEFILTERS dla sumy całości | " + detail
    return score, detail


def _ef_no_tracking(text: str, reference: str = "") -> tuple[float, str]:
    grade = must_have(["dbcontext", "dbset", ["tracking", "śledzen", "change tracker"],
                       ["tylko do odczytu", "read-only", "odczyt", "bez zapisu"],
                       ["pamięc", "alokacj", "przechowywania wpisów"]])
    score, detail = grade(text, reference)
    body = text or ""
    per_query = re.search(r"(?i)\bAsNoTracking(?:WithIdentityResolution)?\b", body)
    configured = re.search(r"(?i)\b(?:QueryTrackingBehavior\s*\.\s*NoTracking(?:WithIdentityResolution)?\b|"
                           r"UseQueryTrackingBehavior\s*\(\s*NoTracking(?:WithIdentityResolution)?\s*\))", body)
    if not (per_query or configured):
        return min(score, 0.5), "brak nazwy metody wyłączającej śledzenie | " + detail
    return score, detail


def _pbi_podstawy(text: str, _reference: str = "") -> tuple[float, str]:
    # F0516: decyzja dla historii to sedno pytania — jej brak tnie do 0.5.
    body = (text or "").lower()
    out = must_have([
        [["import"]],
        [["directquery", "direct query"]],
        [["szybk", "wydajn", "pamiec", "cache", "swiezy", "aktualn", "odswiez"]],
        [["rozmiar", "limit", "obciaz", "obciąż", "zrodl", "źródl"]],
        [["wybierz import", "wybór importu", "wybor importu", "import dla historii",
          "import dla historycznych", "rekomenduję import", "rekomenduje import",
          "stawiam na import", "decyzja: import", "proponuję import",
          "proponuje import"]],
    ])(text, _reference)
    decyzja = any(k in body for k in ("wybierz import", "wybór importu", "wybor importu",
                                      "import dla historii", "import dla historycznych",
                                      "rekomenduję import", "rekomenduje import",
                                      "stawiam na import", "decyzja: import",
                                      "proponuję import", "proponuje import"))
    if not decyzja:
        return min(out[0], 0.5), out[1] + " | brak decyzji dla historii"
    return out


def _dockerfile_artifact(base):
    import re
    def _ev(text, reference=''):
        lines = (text or '').splitlines()
        instructions = [m for line in lines if (m := re.match(r'^\s*(FROM|COPY|RUN|USER|CMD|ENTRYPOINT)\s+(.+?)\s*$', line, re.I))]
        stages = []
        copies = []
        final_user, final_command = None, False
        for instruction in instructions:
            kind, args = instruction.group(1).lower(), instruction.group(2)
            if kind == 'from':
                alias = re.search(r'\s+as\s+([\w.-]+)\s*$', args, re.I)
                stages.append(alias.group(1).lower() if alias else None)
                copies = []  # liczy się kopia w finalnym etapie, nie poprzednim
                final_user, final_command = None, False
            elif kind == 'copy' and len(stages) >= 2:
                source = re.search(r'--from(?:=|\s+)([^\s]+)', args, re.I)
                if source:
                    name = source.group(1).lower()
                    previous = stages[:-1]
                    copies.append(name in previous or (name.isdigit() and int(name) < len(previous)))
            elif kind == 'user' and stages:
                final_user = args.strip().split()[0].split(':', 1)[0].lower()
            elif kind in ('cmd', 'entrypoint') and stages:
                final_command = True
        score, detail = base(text, reference)
        if len(stages) < 2 or not any(copies) or not final_user or final_user in ('root', '0') or not final_command:
            return min(score, .5), 'brak etapów, kopii z wcześniejszego etapu lub nierootowego USER/CMD w finalnym etapie'
        return score, detail
    _ev.requires = base.requires
    return _ev


def _compose_artifact(base):
    import re
    import yaml

    def _environment(raw):
        if isinstance(raw, dict):
            return raw
        if isinstance(raw, list):
            return dict(item.split('=', 1) for item in raw if isinstance(item, str) and '=' in item)
        return {}

    def _env_file_paths(raw):
        items = raw if isinstance(raw, list) else [raw]
        return [item.get('path') if isinstance(item, dict) else item for item in items]

    def _volume_matches(raw, declared):
        for item in raw if isinstance(raw, list) else []:
            if isinstance(item, str):
                parts = item.split(':')
                source, target = (parts[0], parts[1]) if len(parts) >= 2 else (None, None)
            elif isinstance(item, dict) and item.get('type') == 'volume':
                source, target = item.get('source'), item.get('target')
            else:
                continue
            if source in declared and target in ('/var/lib/postgresql/data', '/var/lib/postgresql'):
                return True
        return False

    def _app_has_db_host(app, name):
        env = _environment(app.get('environment'))
        for key, value in env.items():
            if value is None:
                continue
            value = str(value)
            if re.search(r'(?:^|_)host$', str(key), re.I) and value.lower() == str(name).lower():
                return True
            if re.search(r'(?i)(?:host[=:]|@)' + re.escape(str(name)) + r'(?=$|[;:/?\s])', value):
                return True
        return False

    def _ev(text, reference=''):
        body = text or ''
        candidates = re.findall(r'```(?:yaml|yml)?\s*\n(.*?)```', body, re.I | re.S)
        lines = body.splitlines()
        for i, line in enumerate(lines):
            if re.match(r'^services:\s*(?:#.*)?$', line):
                end = i + 1
                while end < len(lines):
                    cur = lines[end]
                    if cur.strip() and not cur[0].isspace() and not re.match(r'^(?:volumes|networks|secrets|configs):\s*(?:#.*)?$', cur):
                        break
                    end += 1
                candidates.append('\n'.join(lines[i:end]))
        valid = False
        for candidate in candidates:
            try:
                doc = yaml.safe_load(candidate)
                services = doc.get('services', {}) if isinstance(doc, dict) else {}
                for db_name, db in services.items():
                    if not isinstance(db, dict) or not re.search(r'(?:^|/)postgres(?::|@|$)', str(db.get('image', '')), re.I):
                        continue
                    env = _environment(db.get('environment', {}))
                    env_file = _env_file_paths(db.get('env_file'))
                    password_value = env.get('POSTGRES_PASSWORD')
                    # environment ma pierwszeństwo nad env_file.
                    password = (bool(re.fullmatch(r'\$\{[^}]+\}', password_value))
                                if isinstance(password_value, str) else
                                'POSTGRES_PASSWORD' not in env and '.env' in env_file)
                    declared = doc.get('volumes') or {}
                    named = isinstance(declared, dict) and _volume_matches(db.get('volumes'), declared)
                    for app_name, app in services.items():
                        if app_name == db_name or not isinstance(app, dict):
                            continue
                        dep = app.get('depends_on', {})
                        spec = dep.get(db_name, {}) if isinstance(dep, dict) else {}
                        if (isinstance(spec, dict) and spec.get('condition') == 'service_healthy'
                            and isinstance(db.get('healthcheck'), dict) and db['healthcheck'].get('test')
                            and named and password and _app_has_db_host(app, db_name)):
                            valid = True
            except (yaml.YAMLError, AttributeError, TypeError):
                continue
        score, detail = base(text, reference)
        if not valid:
            return min(score, .5), 'brak rozpoznanego compose z zależnością, healthcheckiem, wolumenem, hasłem i hostem'
        return score, detail
    _ev.requires = base.requires
    return _ev

def _gof_groups(text: str, _reference: str = "") -> tuple[float, str]:
    """Liczy różne wzorce w sekcji właściwej rodziny; to analiza statyczna."""
    import re
    from ..util import fold_diacritics
    body = fold_diacritics((text or "").lower())
    labels = list(re.finditer(r"\b(kreacyjn\w*|tworcz\w*|creational|strukturaln\w*|structural|behawioraln\w*|behavioral)\b", body))
    patterns = {
        "kreacyj": [r"singleton", r"abstract\s+factory|fabryk\w*\s+abstrakcyjn\w*", r"factory\s+method|metod\w*\s+fabrykuj\w*", r"builder|budownicz\w*", r"prototype|prototyp\w*"],
        "struktural": [r"adapter", r"decorator|dekorator", r"facade|fasad\w*", r"proxy|pelnomocnik", r"composite|kompozyt", r"bridge|most", r"flyweight|pylek"],
        "behawioral": [r"observer|obserwator", r"strategy|strategi\w*", r"command|polecenie", r"state|stan\b", r"template\s+method|metod\w*\s+szablonow\w*", r"chain\s+of\s+responsibility|lancuch\w*\s+odpowiedzialnosc\w*", r"iterator", r"mediator", r"memento|pamiatk\w*", r"visitor|odwiedzajacy", r"interpreter"]
    }
    found = {key: set() for key in patterns}
    for i, label in enumerate(labels):
        word = label.group()
        group = ("kreacyj" if word.startswith(("kreacyj", "tworcz", "creational")) else
                 "struktural" if word.startswith(("struktural", "structural")) else "behawioral")
        end = labels[i + 1].start() if i + 1 < len(labels) else len(body)
        section = body[label.end():end]
        for n, pattern in enumerate(patterns[group]):
            if re.search(r"\b(?:" + pattern + r")\b", section):
                found[group].add(n)
    score = sum(min(len(items), 2) for items in found.values()) / 6
    return round(score, 2), "liczba wzorców: " + ", ".join(f"{key}={len(items)}" for key, items in found.items())


def _android_sdk_structure(text: str, _reference: str = "") -> tuple[float, str]:
    """Statycznie sprawdza katalogi oraz osobne objaśnienia trzech poziomów."""
    import re
    from ..util import fold_diacritics
    body = fold_diacritics((text or "").lower())
    dirs = [any(re.search(pattern, body) for pattern in variants) for variants in (
        (r"\bplatforms\b", r"android\.jar"), (r"\bbuild-tools\b", r"\baapt2?\b", r"\bzipalign\b"),
        (r"\bplatform-tools\b", r"\badb\b"), (r"\bcmdline-tools\b", r"\bsdkmanager\b", r"\bavdmanager\b"))]
    labels = list(re.finditer(r"\b(compile|min|target)\s*sdk(?:version)?\b", body))
    meanings = {"compile": r"kompil|compil|budowan|build", "min": r"najni|najstarsz|minimaln|wspieran|minimum", "target": r"zachowan|deklar|zgodnos|kompatybil|docelow|behavior|opt.in"}
    levels = set()
    for i, label in enumerate(labels):
        end = labels[i + 1].start() if i + 1 < len(labels) else len(body)
        explanation = body[label.end():end]
        if re.search(meanings[label.group(1)], explanation):
            levels.add(label.group(1))
    score = (sum(dirs) + len(levels)) / 7
    # Wszystkie cztery katalogi i trzy poziomy są jawnie wymagane. Wynik 5/7
    # przekracza próg zaliczenia, choć pomija dwa z trzech poziomów API.
    if sum(dirs) < 4 or len(levels) < 3:
        score = min(score, .5)
    return round(score, 2), f"katalogi={sum(dirs)}/4, objaśnione poziomy={len(levels)}/3"


def _android_adb_eval(text: str, _reference: str = "") -> tuple[float, str]:
    """Kontrola statyczna pięciu poleceń i typowych opisów kierunku reverse."""
    import re
    from ..util import fold_diacritics
    body = fold_diacritics((text or "").lower())
    checks = [bool(re.search(pattern, body)) for pattern in (
        r"\badb\s+devices\b", r"\badb\s+install\b", r"\bam\s+start\b",
        r"\blogcat\b", r"\bscreencap\b")]
    # Osobno wymagamy reverse oraz wskazania urządzenie -> komputer/host.
    direction = bool(re.search(r"(?:urzadzeni\w*|telefon\w*|device).{0,100}(?:na host|wskazuje host|do host|do komputer|na komputer|na hosta)", body, re.S))
    direction |= bool(re.search(r"(?:urzadzeni\w*|telefon\w*|device).{0,100}(?:dostep|laczy|laczyc).{0,80}(?:host|komputer)", body, re.S))
    direction |= bool(re.search(r"(?:host|komputer).{0,80}(?:udostepnia|dostepn\w*).{0,80}(?:urzadzeni|telefon)", body, re.S))
    reverse = bool(re.search(r"\badb\s+reverse\b", body)) and direction
    score = (sum(checks) + int(reverse)) / 6
    # Pięć poprawnych poleceń nie zastępuje wyjaśnienia kierunku reverse.
    if not reverse:
        score = min(score, 0.5)
    return round(score, 2), f"polecenia={sum(checks)}/5, kierunek reverse={reverse}"


def _activity_lifecycle_eval(text: str, _reference: str = "") -> tuple[float, str]:
    import re
    body = (text or "").lower()
    starts = [re.search(r"\b" + name + r"\b", body) for name in ("oncreate", "onstart", "onresume")]
    order = all(starts) and starts[0].start() < starts[1].start() < starts[2].start()
    restored = any(x in body for x in ("onrestoreinstancestate", "savedinstance", "bundle"))
    if not order:
        return 0.0, "wymagana kolejność onCreate → onStart → onResume"
    return (1.0, "ok") if restored else (0.5, "brak odtworzenia stanu")


def _android_two_io_eval(text: str, _reference: str = "") -> tuple[float, str]:
    body = (text or "").lower()
    explanation = any(x in body for x in ("zawiesz", "rysuje", "nie odpowiada", "zamraż", "blokuj"))
    coroutine = any(x in body for x in ("coroutine", "korutyn", "lifecyclescope", "viewmodelscope")) and "dispatchers.io" in body and any(x in body for x in ("dispatchers.main", "wraca na main", "wraca na wątek główny"))
    executor = any(x in body for x in ("executor", "thread pool", "pula wątków")) and any(x in body for x in ("runonuithread", "handler", ".post", "+ post"))
    score = 1.0 if explanation and coroutine and executor else (0.5 if explanation and (coroutine or executor) else 0.0)
    return score, f"skutek={explanation}, korutyny={coroutine}, executor={executor}"

def fill() -> None:
    register([
        # =============================================================== SOAP
        Task(key="soap-podstawy", domain="soap", kind="text", difficulty=1,
             tags=["statyczna"],
             title="SOAP: koperta i różnice wobec REST (banalne)",
             prompt=("Z czego składa się komunikat SOAP i czym różni się od REST? "
                     "Wymień elementy koperty i powiedz, jaki protokół transportowy jest typowy."),
             max_tokens=450,
             evaluator=must_have([
                 [["envelope", "koperta"]],
                 [["header", "naglow"]],
                 [["body", "cial"]],
                 [["xml"]],
                 [["http", "https", "smtp"]],
             ]),
             expect="Koperta SOAP = Envelope (Header opcjonalny + Body, ewentualnie Fault). "
                    "Wiadomość jest w XML, zwykle transportowana po HTTP/HTTPS, z WSDL opisującym "
                    "kontrakt. REST to styl oparty na zasobach i metodach HTTP, a SOAP to protokół "
                    "z własną kopertą i kontraktem.",
             solution="SOAP to protokół: Envelope, opcjonalny Header, Body (i Fault w razie błędu), "
                      "wszystko w XML, zwykle po HTTP/HTTPS (bywa SMTP). Kontrakt opisuje WSDL. "
                      "REST to styl architektoniczny na zasobach i metodach HTTP, bez koperty."),

        Task(key="soap-wsdl", domain="soap", kind="text", difficulty=2,
             tags=["statyczna"],
             title="SOAP: WSDL i generowanie klienta",
             prompt=("Do czego służy plik opisujący usługę SOAP (kontrakt XML)? Jak w .NET "
                     "wygenerować z niego klasę klienta (podaj narzędzie) i co się dzieje po stronie "
                     "klienta, gdy usługa zmieni ten opis w sposób niezgodny wstecznie?"),
             max_tokens=900,
             evaluator=must_have([
                 [["wsdl"]],
                 [["kontrakt", "contract", "opis", "interfejs", "schema", "xsd"]],
                 [["svcutil", "add service reference", "dotnet-svcutil", "wsdl.exe", "generuj"]],
                 [["zgodnosc", "kompatybiln", "regeneracj", "ponown", "zlam", "breaking"]],
             ]),
             expect="WSDL to opis kontraktu: operacje, typy (XSD), adresy (binding/port). "
                    "Klienta generuje się przez `dotnet-svcutil` albo „Add Service Reference” w Visual "
                    "Studio (starsze: wsdl.exe). Zmiana kontraktu wymaga regeneracji proxy — inaczej "
                    "klient się rozjedzie (breaking change).",
             solution="WSDL opisuje kontrakt usługi: operacje, typy XSD, bindingi i adresy. "
                      "Klienta generujesz przez dotnet-svcutil (albo Add Service Reference / wsdl.exe). "
                      "Po zmianie kontraktu trzeba proxy zregenerować, bo inaczej wystąpi breaking change."),

        Task(key="soap-pulapka-document-literal", domain="soap", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="SOAP: pułapka document/literal vs rpc/encoded",
             prompt=("W SOAP istnieją dwa style opisu operacji: jeden opisuje cały dokument "
                     "komunikatu, drugi koduje wywołanie metody wraz z parametrami. Wyjaśnij "
                     "różnicę i powiedz, dlaczego współczesne usługi używają niemal wyłącznie "
                     "pierwszego stylu. Podaj nazwy obu stylów oraz wskaż rolę schematu i "
                     "standardu zgodności."),
             max_tokens=550,
             # Dobicie 2026-11-24: luźne tokeny (document/rpc/ws-i/xsd) dawały
             # promptowi 4/4. Grupy to frazy ze wzorca, nieobecne w pytaniu.
             evaluator=must_have([
                 [["document opisuje", "opisuje dokument", "opisuje cały dokument",
                   "opis dokumentu", "styl document"]],
                 [["rpc modeluje", "modeluje operacj", "operację i parametry",
                   "operacje i parametry", "model operacji"]],
                 [["schematu xsd", "schemat xsd", "korzysta ze schematu",
                   "ze schematu", "dokładnie schemą", "dokladnie schema"]],
                 [["encoded nie spełnia", "encoded nie spelnia",
                   "nie spełnia ograniczenia", "nie spelnia ograniczenia",
                   "odrzucane przez ws-i", "zabronione przez ws-i",
                   "nie utożsamiać", "nie utozsamiac",
                   "nie należy utożsamiać", "rpc z encoded"]],
             ]),
             expect="`document/literal` opisuje ciało dokładnie schemą XSD i jest zgodne z WS-I, "
                    "więc działa między platformami. `rpc/encoded` koduje typy w samym XML-u według "
                    "reguł SOAP (xsi:type), co daje problemy z interoperacyjnością i jest zabronione "
                    "przez WS-I Basic Profile.",
             solution="document/literal: ciało zgodne ze schemą XSD, styl zalecany przez WS-I, "
                      "najlepsza interoperacyjność. rpc/encoded: typy kodowane w XML (xsi:type) według "
                      "reguł SOAP 1.1, utrudnia integrację i jest odrzucane przez WS-I Basic Profile."),

        # =========================================================== WEBFORMS
        Task(key="webforms-cykl-zycia", domain="webforms", kind="text", difficulty=2,
             tags=["statyczna"],
             title="WebForms: cykl życia strony",
             prompt=("Wymień w kolejności główne etapy cyklu życia strony ASP.NET WebForms "
                     "i powiedz, w którym z nich odczytywane są wartości z formularza."),
             max_tokens=400,
             evaluator=must_have([
                 [["preinit"]],
                 [["init"]],
                 [["load"]],
                 [["postback", "prerender"]],
                 [["preload", "load", "postback event", "event"]],
             ]),
             expect="PreInit → Init → InitComplete → PreLoad → Load → (control events) → "
                    "LoadComplete → PreRender → SaveState → Render → Unload. Wartości z formularza "
                    "są już dostępne w Load i później (wczytane podczas LoadPostData/ProcessPostData "
                    "po Init).",
             solution="Kolejność: PreInit, Init, InitComplete, PreLoad, Load, zdarzenia "
                      "(np. Button.Click), LoadComplete, PreRender, SaveState, Render, Unload. "
                      "Wartości posterunkowe są wczytywane po Init (LoadPostData) i dostępne od Load."),

        Task(key="webforms-viewstate", domain="webforms", kind="text", difficulty=2,
             tags=["statyczna"],
             title="WebForms: ViewState — do czego i kiedy wyłączyć",
             prompt=("Czym jest ViewState w WebForms, jak jest przenoszony między żądaniami "
                     "i kiedy warto go wyłączyć? Wspomnij o bezpieczeństwie."),
             max_tokens=900,
             evaluator=must_have([
                 [["hidden", "ukryt", "__viewstate", "pole"]],
                 [["base64", "zakodowan", "serializowan"]],
                 [["szyfrowan", "machash", "signed", "podpis", "widoczn"]],
                 [["duz", "rozmiar", "payload", "waga", "zmniejsz", "wylacz"]],
             ]),
             expect="ViewState to zakodowany w base64 stan kontrolek w ukrytym polu `__ViewState` "
                    "wysyłanym do klienta. Można go podpisać (MAC) i zaszyfrować; wyłącza się go dla "
                    "dużych gridów (rozmiar strony) i wszędzie tam, gdzie dane nie mogą wyciec do klienta.",
             solution="ViewState to serializowany stan kontrolek w ukrytym polu __ViewState, "
                      "kodowany base64 i podpisywany (MAC), opcjonalnie szyfrowany. Wyłączać przy dużych "
                      "gridach (rozmiar, payload) i danych wrażliwych — base64 to nie szyfrowanie."),

        Task(key="webforms-pulapka-isenpostback", domain="webforms", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="WebForms: pułapka IsPostBack w Page_Load",
             prompt=("Programista wypełnia listę rozwijaną na stronie w każdym odświeżeniu "
                     "strony, bez rozróżnienia pierwszego wejścia od odpowiedzi zwrotnej. Co się "
                     "stanie z wyborem użytkownika i jak to naprawić? Nazwij właściwość strony, "
                     "której należy użyć w warunku."),
             max_tokens=900,
             evaluator=must_have([
                 [["nadpis", "nadpisuj", "reset", "przywrac", "gub", "zeruje", "kasuje"]],
                 [["ispostback", "!ispostback", "if (!isp"]],
                 [["viewstate", "stan", "odtworz", "selectedvalue"]],
             ]),
             expect="Przy każdym postbacku lista jest ponownie wypełniana, więc wybór użytkownika "
                    "zostaje nadpisany/resetowany. Naprawa: wypełniać tylko gdy `!IsPostBack`.",
             solution="Wybór zostanie nadpisany — lista jest odtwarzana przy każdym postbacku i traci "
                      "SelectedValue. Poprawka: `if (!IsPostBack) { /* wypełnij listę */ }`."),

        # ================================================================ MVVM
        Task(key="mvvm-podstawy", domain="mvvm", kind="text", difficulty=1,
             tags=["statyczna"],
             title="MVVM: trzy warstwy i kierunek zależności (banalne)",
             prompt=("Wzorzec MVVM dzieli aplikację na trzy warstwy. Opisz rolę każdej z nich, "
                     "powiedz, kto o kim wie (kierunek zależności), i wyjaśnij, czym warstwa "
                     "pośrednicząca różni się od kontrolera z MVC. Podaj nazwy warstw."),
             max_tokens=600,
             evaluator=must_have([
                 [["model"]],
                 [["view"]],
                 [["viewmodel"]],
                 [["binding", "powiazan", "wiazan"]],
                 [["controller", "kontroler"]],
             ]),
             expect="Model = dane i logika biznesowa. View = warstwa prezentacji (XAML), zna "
                    "ViewModel przez binding. ViewModel = stan i zachowanie widoku, nie zna View. "
                    "W MVC kontroler obsługuje żądanie i wybiera widok; w MVVM widok wiąże się z "
                    "ViewModellem deklaratywnie i nie ma kontrolera pośrodku.",
             solution="Model: dane i reguły. View: XAML, zna ViewModel przez binding (DataContext). "
                      "ViewModel: właściwości i komendy, nie zna View. W MVC kontroler pośredniczy "
                      "w żądaniu i wyborze widoku; w MVVM rolę tę przejmuje binding."),

        Task(key="mvvm-inotify", domain="mvvm", kind="text", difficulty=2,
             tags=["statyczna"],
             title="MVVM: INotifyPropertyChanged i komendy",
             prompt=("Jak powiadomić View o zmianie właściwości w ViewModelu? Podaj wzorzec "
                     "implementacji i wyjaśnij, jak podpiąć przycisk bez code-behind."),
             max_tokens=900,
             evaluator=must_have([
                 [["inotifypropertychanged"]],
                 [["propertychanged", "propertychangedeventargs", "raiser"]],
                 [["icommand", "command", "relaycommand", "delegatecommand"]],
                 [["binding", "bind"]],
             ]),
             expect="ViewModel implementuje INotifyPropertyChanged i w setterze podnosi "
                    "PropertyChanged (najlepiej przez CallerMemberName). Przycisk wiąże się przez "
                    "`Command=\"{Binding ZapiszCommand}\"` z implementacją ICommand (RelayCommand).",
             solution="Implementujesz INotifyPropertyChanged, a setter podnosi PropertyChanged "
                      "(CallerMemberName podaje nazwę). Przycisk: Command=\"{Binding ZapiszCommand}\" "
                      "z ICommand, np. RelayCommand/DelegateCommand — bez code-behind."),

        Task(key="mvvm-pulapka-logika-w-codebehind", domain="mvvm", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="MVVM: pułapka logiki w code-behind",
             prompt=("Aplikacja WPF opisana jako MVVM ma w pliku widoku procedurę obsługi kliknięcia, "
                     "która zapisuje dane do bazy. Wyjaśnij, dlaczego to łamie wzorzec, jak "
                     "przenieść logikę do warstwy pośredniczącej — nazwij mechanizm wiązania akcji — "
                     "i co zyskujesz w testach jednostkowych."),
             max_tokens=1000,
             evaluator=must_have([
                 [["code-behind", "codebehind", "kodzie za", "za widokiem"]],
                 [["command", "icommand", "relaycommand"]],
                 [["test", "testowaln", "unit test", "jednostkow"]],
                 [["viewmodel", "separacj", "rozdziel", "sprzezenie", "sprzęż"]],
             ]),
             expect="Logika biznesowa w code-behind jest nierozdzielna od widoku: nie da się jej "
                    "przetestować jednostkowo ani użyć w innym widoku. Przenieś ją do metody/komendy "
                    "w ViewModelu (ICommand), a widok niech tylko wywołuje komendę. Zysk: testy "
                    "jednostkowe bez UI i brak sprzężenia z kontrolkami.",
             solution="Code-behind wiąże logikę z UI — nie da się jej przetestować ani użyć ponownie. "
                      "Przenieś zapis do komendy w ViewModelu (ICommand), widok tylko wykonuje "
                      "Command=\"{Binding ZapiszCommand}\". Zyskujesz testy jednostkowe bez okna."),

        # =================================================== WZORCE PROJEKTOWE
        Task(key="wzorce-podstawy", domain="wzorce", kind="text", difficulty=1,
             tags=["statyczna"],
             title="Wzorce projektowe: trzy grupy i po dwa przykłady (banalne)",
             prompt=("Podziel wzorce projektowe GoF na trzy grupy i podaj po dwa przykłady wzorców "
                     "z każdej grupy."),
             max_tokens=600,
             evaluator=_gof_groups,
             expect="Kreacyjne (Singleton, Factory Method, Builder, Prototype, Abstract Factory), "
                    "strukturalne (Adapter, Decorator, Facade, Proxy, Composite), behawioralne "
                    "(Observer, Strategy, Command, State, Template Method).",
             solution="Kreacyjne: Singleton, Factory Method, Builder. Strukturalne: Adapter, "
                      "Decorator, Facade. Behawioralne: Observer, Strategy, Command."),

        Task(key="wzorce-strategia", domain="wzorce", kind="text", difficulty=2,
             tags=["statyczna"],
             title="Wzorzec Strategy: kiedy zamiast łańcucha if-ów",
             prompt=("Opisz wzorzec Strategy. Kiedy warto go użyć zamiast `if/else` lub `switch`? "
                     "Podaj przykład z kodu, który zastępujesz."),
             max_tokens=900,
             evaluator=must_have([
                 [["interfejs", "interface", "abstrakcj"]],
                 [["kontekst", "context", "klient"]],
                 [["if", "switch", "warunk"]],
                 [["wymienialn", "zamienn", "podmien", "wariant", "algorytm"]],
             ]),
             expect="Strategy wyciąga rodzinę algorytmów do wspólnego interfejsu, a kontekst "
                    "deleguje wywołanie do aktualnie wstrzykniętego wariantu. Zamiast rosnącego "
                    "`switch` po typie dodajesz nową klasę implementującą interfejs — bez zmiany "
                    "kodu, który jej używa (Open/Closed).",
             solution="Interfejs ze wspólną operacją, kilka klas z wariantami algorytmu, kontekst "
                      "trzymający referencję. Zamiast switch/if po typie wybierasz obiekt — dodanie "
                      "wariantu to nowa klasa, bez ruszania kontekstu (OSP)."),

        Task(key="wzorce-fabryka-vs-builder", domain="wzorce", kind="text", difficulty=2,
             tags=["statyczna"],
             title="Factory Method vs Builder — co wybrać",
             prompt=("Porównaj dwa wzorce kreacyjne: jeden tworzy jeden z kilku typów obiektów "
                     "w jednym kroku, drugi składa obiekt z wielu opcjonalnych części. Podaj nazwy "
                     "obu wzorców i wyjaśnij, kiedy drugi jest lepszy — z konkretnym przykładem "
                     "obiektu, który ma wiele opcjonalnych ustawień."),
             max_tokens=900,
             evaluator=must_have([
                 [["factory", "fabryk"]],
                 [["builder", "budownicz"]],
                 # „opcjonaln" i „krok" SĄ w treści zadania — punkt musi wymagać nazwy
                 # problemu (teleskop konstruktorów), nie powtórzenia słów z promptu
                 [["teleskop", "konstruktor z wieloma", "8 argument", "ośmiu argument",
                   "duzo argument", "wielu argument"]],
                 [["build()", "fluent", "łańcuch wywoła", "lancuch wywola", "krok po kroku"]],
             ]),
             expect="Factory Method tworzy obiekt jednym wywołaniem, ukrywając wybór klasy. Builder "
                    "składa obiekt krok po kroku i sprawdza się przy wielu opcjonalnych parametrach "
                    "(np. `HttpRequestBuilder().WithUrl().WithHeader().WithTimeout().Build()`) — "
                    "unika „teleskopu konstruktorów” i łańcuchów nulli.",
             solution="Fabryka: jedno wywołanie, wybór implementacji po parametrze. Builder: budowa "
                      "krok po kroku (fluent), idealny przy wielu opcjonalnych polach — zamiast "
                      "konstruktora z 8 argumentami. Dodatkowo Build() może walidować kompletność."),

        Task(key="wzorce-pulapka-singleton", domain="wzorce", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="Wzorzec Singleton: pułapka globalnego stanu i testów",
             prompt=("Wzorzec zapewniający dokładnie jedną instancję klasy bywa uznawany za "
                     "antywzorzec. Podaj dwa konkretne problemy, jakie wprowadza (jeden dotyczy "
                     "testów, drugi współbieżności przy leniwej inicjalizacji), i wskaż alternatywę "
                     "opartą na odwróceniu sterowania."),
             max_tokens=800,
             evaluator=must_have([
                 [["globaln", "global"]],
                 # „test" i „współbieżność" są w treści zadania — punkt wymaga nazwy
                 # PROBLEMU (izolacja, kolejność, synchronizacja), nie powtórzenia słów
                 [["kolejnosc", "kolejność", "izolacj", "wspoldzielon", "współdzielon",
                   "mockowanie", "zamockow", "podmienic", "podmienić"]],
                 [["synchronizacj", "blokad", "lock", "double-check", "double check",
                   "wyscig", "wyścig", "race condition"]],
                 [["di", "wstrzykiwan", "injection", "kontener", "scope"]],
             ]),
             expect="Singleton to globalny stan: testy współdzielą instancję i trudno je zamockować "
                    "(kolejność testów ma znaczenie). W wielowątkowości trzeba pilnować inicjalizacji "
                    "(lazy + lock, double-checked locking). Alternatywa: wstrzykiwanie zależności (DI) "
                    "z odpowiednim cyklem życia — jedna instancja w kontenerze zamiast statycznego pola.",
             solution="Globalny stan łamie izolację testów (współdzielona instancja, kolejność ma "
                      "znaczenie, mockowanie boli) i wymaga synchronizacji przy leniwej inicjalizacji "
                      "w wielu wątkach. Zamiast tego DI z cyklem życia singleton w kontenerze — "
                      "jedna instancja, ale wstrzykiwana i podmienialna w testach."),

        # ============================================================ DOCKER
        Task(key="docker-podstawy", domain="docker", kind="text", difficulty=1,
             tags=["statyczna"],
             title="Docker: obraz vs kontener, warstwy (banalne)",
             prompt=("Czym różni się obraz od kontenera? Co to są warstwy i dlaczego kolejność "
                     "instrukcji w Dockerfile ma znaczenie dla cache?"),
             max_tokens=900,
             evaluator=must_have([
                 ['niezmienny', 'read-only', 'szablon', 'nie ulega zmianie'],
                 ['warstwa zapisywalna', 'zapisywaln', 'warstwa do zapisu', 'zmiany znikaja'],
                 ['przebudow', 'unieważnia', 'uniewaznia', 'wszystkie późniejsze'],
                 ['kolejność', 'kolejnosc', 'od najrzadziej', 'najpierw zależności'],
             ]),
             expect="Obraz to niezmienny szablon (read-only warstwy), kontener to uruchomiona "
                    "instancja z dodatkową warstwą zapisywalną. Każda instrukcja Dockerfile tworzy "
                    "warstwę; zmiana wcześniejszej unieważnia cache wszystkich kolejnych — dlatego "
                    "`COPY requirements.txt` + `pip install` daje się przed `COPY . .`.",
             solution='Obraz = niezmienny szablon z warstw read-only; kontener = uruchomiony obraz + warstwa zapisywalna, w której zmiany znikają po usunięciu kontenera. Każda instrukcja to warstwa i punkt cache — zmiana wcześniejszej przebudowuje wszystkie późniejsze, więc kolejność ma znaczenie: najpierw zależności, potem kod, żeby cache działał.'),

        Task(key="dockerfile-multistage", domain="docker", kind="text", difficulty=2,
             tags=["statyczna"],
             title="Dockerfile: build wieloetapowy i mały obraz",
             prompt=("Napisz szkielet Dockerfile wieloetapowego dla aplikacji Node/Python: etap "
                     "budowania i etap uruchomienia na małym obrazie bazowym. Wyjaśnij, po co "
                     "`--from` i `USER`."),
             max_tokens=1050,
             evaluator=_dockerfile_artifact(must_have([
                 ['tylko wynik', 'tylko artefakt', 'bez toolchaina', 'bez kompilatora', 'nie ma toolchaina'],
                 ['niezmienny szablon', 'read-only', 'tylko do odczytu', 'warstwa zapisywalna'],
                 ['nie-root', 'mniejsza powierzchnia', 'mniejsze ryzyko', 'bez uprawnień roota'],
                 ['mniejszy obraz', 'mniejszy rozmiar', 'kilkaset mb', 'kilka mb', 'smuklejsz'],
             ])),
             expect="Etap 1 (`FROM node:20 AS builder`) instaluje zależności i buduje artefakt. "
                    "Etap 2 (`FROM node:20-slim`) kopiuje tylko wynik przez `COPY --from=builder`. "
                    "Dzięki temu w obrazie nie ma kompilatorów i dev-dependencji (mniejszy obraz, "
                    "mniejsza powierzchnia ataku). `USER` uruchamia proces jako nie-root.",
             solution='FROM node:20 AS builder\nWORKDIR /app\nCOPY package*.json ./\nRUN npm ci && npm run build\n\nFROM node:20-slim\nWORKDIR /app\nCOPY --from=builder /app/dist ./dist\nCOPY --from=builder /app/node_modules ./node_modules\nUSER node\nCMD ["node","dist/index.js"]\n\nCOPY --from bierze tylko wynik z etapu budowania: w obrazie nie ma toolchaina, a baza slim daje mniejszy obraz i mniejszy rozmiar calosci. USER node uruchamia jako nie-root, wiec mniejsza powierzchnia ataku. Obraz jest niezmienny i tylko do odczytu, a uruchomienie dokłada warstwe zapisywalna, dlatego obraz jest szablonem, a kontener to uruchomiona kopia.'),

        Task(key="docker-pulapka-latest-tag", domain="docker", kind="text", difficulty=2,
             tags=["statyczna", "edge"],
             title="Docker: pułapka tagu `latest` i pinned wersji",
             prompt=("Dlaczego `FROM python:latest` w produkcji jest złym pomysłem? Co się dzieje "
                     "przy `docker build` za pół roku i jak to naprawić? Wspomnij o digest."),
             max_tokens=900,
             evaluator=must_have([
                 ['przesuwa', 'przesuw', 'wskazuje na najnowsze', 'nie jest powtarzalny', 'niepowtarzaln'],
                 ['konkretną wersję', 'konkretna wersje', 'pinuj', 'przypnij'],
                 ['nigdy się nie zmienia', 'nie zmienia sie', 'niezmienn', 'sha256'],
                 ['zależy od dnia', 'zalezy od dnia', 'inny obraz', 'rozjedzie', 'w innym czasie'],
             ]),
             expect="`latest` to tylko domyślna etykieta, która przesuwa się przy nowych wydaniach — "
                    "ten sam Dockerfile za pół roku zbuduje inny obraz (może z innym Pythonem i "
                    "innymi bibliotekami). Pinuj konkretny tag (`python:3.12.7-slim`) albo digest "
                    "(`python@sha256:...`), który jest niezmienny.",
             solution="latest wskazuje na najnowsze wydanie i przesuwa się — build za pół roku da inny "
                      "obraz, więc wynik nie jest powtarzalny. Pinuj konkretną wersję (python:3.12.7-slim) "
                      "lub digest sha256, który nigdy się nie zmienia."),

        Task(key="docker-compose-uslugi", domain="docker", kind="text", difficulty=2,
             tags=["statyczna"],
             title="docker compose: dwie usługi i sieć",
             prompt=("Napisz fragment `compose.yaml` z aplikacją i PostgreSQL: aplikacja ma czekać na "
                     "bazę (`depends_on` z healthcheck), dane bazy mają być w wolumenie, a hasło "
                     "brać z pliku `.env`. Wyjaśnij, jak aplikacja znajdzie bazę po nazwie hosta."),
             max_tokens=1150,
             evaluator=_compose_artifact(must_have([
                 ['nazwa serwisu', 'nazwie serwisu', 'nazwą hosta jest', 'nazwa uslugi', 'nazwy usługi'],
                 ['dns', 'rozwiązuje', 'rozwiazuje', 'rozwiązywanie nazw', 'wbudowany dns'],
                 ['service_healthy', 'czeka na zdrowie', 'zdrowie kontenera', 'zależność od stanu'],
                 ['nazwany wolumen', 'named volume', 'zarządzany przez docker', 'zarzadzany przez docker'],
             ])),
             expect="Usługi w jednej sieci domyślnej rozwiązują się po nazwie serwisu (`db`), więc "
                    "connection string to `Host=db`. `depends_on: condition: service_healthy` "
                    "czeka na healthcheck. Wolumen nazwany trzyma dane po `docker compose down`.",
             solution="services:\n  app:\n    build: .\n    environment:\n      - ConnectionStrings__db=Host=db;Database=app;Username=app\n"
                      "    depends_on:\n      db:\n        condition: service_healthy\n  db:\n    image: postgres:16\n"
                      "    env_file: .env\n    volumes:\n      - pgdata:/var/lib/postgresql/data\n"
                      "    healthcheck:\n      test: [\"CMD-SHELL\", \"pg_isready -U app\"]\n      interval: 5s\n"
                      "volumes:\n  pgdata:\n\nW sieci compose obowiązuje wbudowany DNS: nazwa serwisu `db` jest nazwą hosta, więc `depends_on` z warunkiem service_healthy pilnuje, żeby baza była gotowa, a dane trzyma nazwany wolumen."),

        Task(key="docker-build-cache", domain="docker", kind="text", difficulty=2,
             tags=["statyczna"],
             title="Docker: cache warstw w praktyce (jak nie przebudowywać wszystkiego)",
             prompt=("Dockerfile robi `COPY . .` przed `RUN pip install -r requirements.txt`. Każda "
                     "zmiana w kodzie powoduje ponowną instalację wszystkich paczek. Wyjaśnij dlaczego "
                     "i podaj poprawną kolejność instrukcji oraz rolę `.dockerignore`."),
             max_tokens=1000,
             evaluator=must_have([
                 ['unieważnia', 'uniewaznia', 'psuje cache', 'trafia cała warstwa', 'zmienia sie kontekst'],
                 ['najpierw zależności', 'najpierw zaleznosci', 'przed kopiowaniem kodu', 'requirements przed'],
                 ['kontekst', 'kontekstu', 'wysyła mniej', 'wysyla mniej', 'mniejszy kontekst'],
                 ['rzedko', 'rzadko', 'stabiln', 'nie zmieniają się', 'nie zmieniaja sie'],
             ]),
             expect="`COPY . .` tworzy warstwę z całym kodem — zmiana jednego pliku unieważnia cache "
                    "wszystkich kolejnych instrukcji, w tym `pip install`. Kolejność: najpierw "
                    "`COPY requirements.txt`, potem `RUN pip install`, a na końcu `COPY . .`. "
                    "`.dockerignore` zmniejsza kontekst builda (bez .git, node_modules, __pycache__).",
             solution='COPY . . przed pip install sprawia, że każda zmiana kodu unieważnia cache instalacji. Poprawnie: najpierw zależności — COPY requirements.txt . , potem RUN pip install -r requirements.txt , na końcu COPY . . ; warstwa z paczkami zostaje w cache, bo zależności zmieniają się rzadko. .dockerignore wycina .git, node_modules i __pycache__ z kontekstu, więc wysyła mniej danych, a przebudowa unieważnia mniej warstw.'),

        # ======================================================== KUBERNETES
        Task(key="k8s-podstawy", domain="kubernetes", kind="text", difficulty=1,
             tags=["statyczna"],
             title="Kubernetes: Pod, Deployment, Service (banalne)",
             prompt=("Opisz trzy podstawowe obiekty Kubernetes: najmniejszą jednostkę uruchomieniową, "
                     "kontroler pilnujący zadanej liczby kopii oraz obiekt sieciowy. Wskaż, który "
                     "z nich sam odtwarza zniszczone instancje, a który daje niezmienny punkt "
                     "wejścia. Podaj ich nazwy."),
             max_tokens=500,
             evaluator=must_have([
                 [["pod"]],
                 [["deployment", "replicaset"]],
                 [["service"]],
                 # "odtwarza"/"utrzymuje" były w promptcie — zamienione na synonimy techniczne
                 [["replikacj", "replica set", "replicaset", "samoczynn", "uzupełnia"]],
                 [["cluster ip", "clusterip", "dns", "load balanc", "wirtualn"]],
             ]),
             expect="Pod to najmniejsza jednostka (kontenery dzielące sieć). Deployment zarządza "
                    "ReplicaSetem i odtwarza Pody do zadanej liczby replik. Service daje stały adres "
                    "DNS i równoważy ruch między Pody (ich IP się zmieniają).",
             solution="Pod = kontenery na wspólnej sieci. Deployment pilnuje liczby replik i odtwarza "
                      "Pody po awarii (przez ReplicaSet). Service to stabilny adres DNS + load "
                      "balancing na zmieniające się Pody."),

        Task(key="k8s-deployment-yaml", domain="kubernetes", kind="text", difficulty=2,
             tags=["statyczna"],
             title="Kubernetes: manifest Deployment z probes",
             prompt=("Napisz manifest Deployment: 3 repliki, obraz `app:1.2`, limity CPU i RAM "
                     "oraz DWIE sondy na ścieżce `/health` — jedną sprawdzającą gotowość do "
                     "przyjmowania ruchu, drugą sprawdzającą żywotność procesu. Wyjaśnij różnicę "
                     "między nimi (kiedy Kubernetes reaguje restartem, a kiedy odcina ruch)."),
             max_tokens=1250,
             evaluator=must_have([
                 [["replicas"]],
                 [["readinessprobe"]],
                 [["livenessprobe"]],
                 [["resources", "limits", "requests"]],
                 [["httpget", "/health", "health"]],
             ]),
             expect="readinessProbe mówi, kiedy Pod może przyjmować ruch (nie przechodzi → wyłączony "
                    "z Service, ale żyje). livenessProbe mówi, czy proces żyje (nie przechodzi → "
                    "restart kontenera). Deployment z replicas: 3, resources.limits i probes na /health.",
             solution=("```yaml\napiVersion: apps/v1\nkind: Deployment\nmetadata:\n  name: app\n"
                       "spec:\n  replicas: 3\n  selector:\n    matchLabels: {app: app}\n"
                       "  template:\n    metadata:\n      labels: {app: app}\n    spec:\n"
                       "      containers:\n        - name: app\n          image: app:1.2\n"
                       "          resources:\n            limits: {cpu: 500m, memory: 256Mi}\n"
                       "          readinessProbe:\n            httpGet: {path: /health, port: 8080}\n"
                       "          livenessProbe:\n            httpGet: {path: /health, port: 8080}\n```\n"
                       "readiness: gdy sonda nie przechodzi, Pod nie przyjmuje ruchu z Service. "
                       "liveness: niepowodzenie może spowodować restart kontenera.")),

        Task(key="k8s-pulapka-brak-limits", domain="kubernetes", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="Kubernetes: pułapka braku requests/limits i OOMKilled",
             prompt=("Pod działa lokalnie, ale w klastrze jest wielokrotnie ubijany przez "
                     "mechanizm kontroli pamięci. Podaj dwie przyczyny wynikające z konfiguracji "
                     "zasobów kontenera (minimalne gwarancje vs twardy sufit) i wyjaśnij, dlaczego "
                     "brak zadeklarowanego minimum psuje rozmieszczanie Podów na węzłach."),
             max_tokens=1000,
             evaluator=must_have([
                 [["oomkilled", "oom"]],
                 [["limits", "limit"]],
                 [["requests", "request"]],
                 [["memory", "ram", "pamiec", "heap"]],
                 [["planowan", "scheduler", "qos", "evict", "brak miejsca"]],
             ]),
             expect="Limit memory i OOM; requests służą planowaniu. Zależnie od admission sam limit może zostać skopiowany do request. Klasa QoS zależy od CPU i pamięci wszystkich kontenerów.",
             solution=("OOMKilled może wystąpić, gdy limit memory jest za niski względem szczytu "
                       "aplikacji. Innym mechanizmem jest eviction przy presji pamięci węzła. "
                       "Requests służą schedulerowi do planowania, więc brak obu deklaracji lub "
                       "zbyt mały request może sprzyjać nadmiernemu upakowaniu. Jeśli podano limit "
                       "bez request, a admission nie określił innego request, Kubernetes kopiuje "
                       "limit do request. BestEffort oznacza brak requests i limits CPU oraz pamięci. "
                       "Przy równych dodatnich requests i limits CPU oraz memory wszystkich kontenerów "
                       "QoS jest Guaranteed, a nie BestEffort. Profiluj zużycie i diagnozuj przyczynę.")),

        Task(key="k8s-svc-typ-clusterip", domain="kubernetes", kind="text", difficulty=2,
             tags=["statyczna"],
             title="Kubernetes: typy Service i Ingress",
             prompt=("W Kubernetes dostęp do usługi można wystawić na trzy sposoby: tylko wewnątrz "
                     "klastra, przez port na każdym węźle, albo przez zewnętrzny balanser. Nazwij te "
                     "trzy typy i opisz różnice. Do czego służy dodatkowy obiekt warstwy HTTP i "
                     "dlaczego zwykle wystarcza on zamiast osobnego balansera dla każdej usługi?"),
             max_tokens=1000,
             evaluator=must_have([
                 [["clusterip"]],
                 [["nodeport"]],
                 [["loadbalancer"]],
                 [["ingress", "ingres"]],
                 [["http", "host", "routing", "sciezk", "tls"]],
             ]),
             expect="ClusterIP: wewnętrzny adres w klastrze. NodePort: wystawia port na każdym "
                    "węźle (30000-32767) — do testów. LoadBalancer: jeden zewnętrzny LB na usługę "
                    "(kosztowny). Ingress to jedno wejście HTTP(S) z routingiem po hoście/ścieżce "
                    "i TLS — jeden LB obsługuje wiele usług.",
             solution="ClusterIP: tylko wewnątrz klastra. NodePort: port na każdym węźle, do "
                      "debugowania. LoadBalancer: zewnętrzny LB per usługa (drogi). Ingress: jedno "
                      "wejście HTTP z routingiem po host/ścieżce i TLS, więc nie potrzebujesz "
                      "LB na każdą usługę."),

        # =========================================================== POWER BI
        Task(key="pbi-podstawy", domain="powerbi", kind="text", difficulty=1,
             tags=["statyczna"],
             title="Power BI: tryby import vs DirectQuery (banalne)",
             prompt=("Power BI oferuje dwa tryby pobierania danych: jeden kopiuje dane do modelu, "
                     "drugi odpytuje źródło na bieżąco. Podaj nazwy obu trybów, po jednej zalecie "
                     "i jednej wadzie każdego oraz wskaż, który wybrać dla danych historycznych "
                     "o dużym wolumenie."),
             max_tokens=350,
             # F0516: prompt żąda DECYZJI dla historii — sam opis trybów nie wystarcza.
             evaluator=_pbi_podstawy,
             expect="Import: dane skopiowane do modelu, szybkie zapytania, ale trzeba odświeżać i "
                    "obowiązuje limit rozmiaru modelu. DirectQuery: zapytania lecą do źródła na "
                    "bieżąco (świeże dane, bez kopii), ale wolniejsze i obciąża źródło.",
             solution="Import: kopia w modelu → bardzo szybko, ale trzeba odświeżać i jest limit "
                      "rozmiaru. DirectQuery: dane na bieżąco ze źródła, ale każde kliknięcie to "
                      "zapytanie do źródła — wolniej i obciąża bazę. Dla dużych danych "
                      "historycznych wybierz Import — o ile kompresja, dostęp i pojemność "
                      "na to pozwalają; sam wolumen nie przesądza."),

        Task(key="pbi-model-gwiazda", domain="powerbi", kind="text", difficulty=2,
             tags=["statyczna"],
             title="Power BI: model gwiazdy i relacje",
             prompt=("Wyjaśnij, dlaczego w Power BI zaleca się schemat z centralną tabelą zdarzeń "
                     "i otaczającymi ją tabelami opisowymi, zamiast jednej szerokiej tabeli. Jak "
                     "ustawić powiązania między nimi, żeby filtr tabeli opisowej działał na "
                     "zdarzenia? Podaj nazwę zalecanego schematu i typ kardynalności."),
             max_tokens=1000,
             # F0517: filtr płynie wymiar→fakt; odwrócona strzałka to błąd.
             evaluator=reject_specific_claim(must_have([
                 [["gwiazd", "star"]],
                 [["fakt", "fakty"]],
                 [["wymiar", "dimension"]],
                 [["relacj", "relationship"]],
                 [["jeden do wielu", "1:n", "kierunek", "single"]],
             ]), ["od faktu do wymiaru", "od wiele do", "wiele do 1", "wiele do jeden",
                   "fakt filtruje wymiar", "filtr płynie od faktu", "filtr plynie od faktu",
                   "od strony wiele do jeden"]),
             expect="Model gwiazdy: tabela faktów z kluczami obcymi + wymiary opisowe. Mniejszy "
                    "rozmiar (brak duplikacji), prostsze DAX i lepsza kompresja. Relacje: wymiar "
                    "(1) → fakt (wiele), kierunek filtrowania jednokierunkowy, wymiary po stronie "
                    "„1”, fakty po „wiele”.",
             solution="Gwiazda: fakty (klucze + miary) i wymiary (atrybuty). Mniej duplikacji, "
                      "lepsza kompresja, prostszy DAX. Relacja jeden do wielu: wymiar po stronie "
                      "1, fakt po stronie wiele; kierunek filtrowania single (od wymiaru do faktu)."),

        Task(key="pbi-pulapka-dax-filtr", domain="powerbi", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="Power BI: pułapka CALCULATE i context transition",
             prompt=("Masz miarę sumującą kolumnę kwoty i chcesz policzyć udział procentowy w "
                     "całości. Dzielenie miary przez nią samą daje zawsze 100%. Wyjaśnij, dlaczego "
                     "tak się dzieje — jaki mechanizm odpowiada za zawężenie kontekstu — i napisz "
                     "poprawną miarę. Podaj nazwy dwóch funkcji DAX, które są do tego potrzebne."),
             max_tokens=700,
             # F0518: ALLSELECTED honoruje wybór zewnętrzny (selected total),
             # to NIE jest suma całkowita niezależna od krajalnicy.
             evaluator=reject_specific_claim(_pbi_grand_total, ["allselected ignoruje", "ignoruje wybór w krajalnicy",
                   "ignoruje wybor w krajalnicy", "ignoruje krajalnic",
                   "niezależnie od zaznaczonych", "niezaleznie od zaznaczonych",
                   "allselected zawsze", "allselected daje sumę całkowitą",
                   "allselected daje sume calkowita"]),
             expect="Licznik i mianownik liczą się w tym samym kontekście filtra, więc zawsze 1. "
                    "Trzeba usunąć filtr w mianowniku: "
                    "`DIVIDE(SUM(fakt[kwota]), CALCULATE(SUM(fakt[kwota]), ALL(fakt)))`. "
                    "ALL/REMOVEFILTERS czyści kontekst, CALCULATE zmienia go dla mianownika.",
             solution="Bez usunięcia filtra MIANNOWNIK liczy to samo co licznik → 1. Poprawnie: "
                      "DIVIDE(SUM(fakt[kwota]), CALCULATE(SUM(fakt[kwota]), ALL(fakt))) — ALL czyści "
                      "KONTEKST FILTRU dla MIANOWNIKA, CALCULATE go modyfikuje."),

        # ======================================================= VISUAL BASIC
        Task(key="vb-podstawy", domain="vbnet", kind="text", difficulty=1,
             tags=["statyczna"],
             title="Visual Basic .NET: składnia podstaw (banalne)",
             prompt=("Napisz w VB.NET funkcję, która przyjmuje listę liczb całkowitych i zwraca ich "
                     "sumę parzystych. Wspomnij, czym różni się `Dim` od `Dim ... As Integer` "
                     "przy `Option Strict`."),
             max_tokens=600,
             evaluator=must_have([
                 [["function", "funkcja"]],
                 [["for each", "foreach", "for "]],
                 [["mod", "modulo"]],
                 [["option strict", "optionstrict"]],
                 [["as integer", "typ", "deklaracj"]],
             ]),
             expect="Function SumaParzystych(liczby As IEnumerable(Of Integer)) As Integer ... For Each "
                    "n In liczby ... If n Mod 2 = 0 Then suma += n. `Dim x` bez typu to Object "
                    "(późne wiązanie) — z Option Strict On jest to błąd/wymaga jawnej konwersji; "
                    "`Dim x As Integer` daje wczesne wiązanie i sprawdzanie typów.",
             solution="Function SumaParzystych(liczby As IEnumerable(Of Integer)) As Integer\n"
                      "    Dim suma As Integer = 0\n    For Each n In liczby\n"
                      "        If n Mod 2 = 0 Then suma += n\n    Next\n    Return suma\nEnd Function\n\n"
                      "Dim x bez typu = Object (późne wiązanie); Option Strict On wymusza jawne typy."),

        Task(key="vb-procedury-zdarzenia", domain="vbnet", kind="text", difficulty=2,
             tags=["statyczna"],
             title="VB.NET: Handles, WithEvents i zdarzenia",
             prompt=("Jak w VB.NET podpiąć zdarzenie przycisku bez ręcznej subskrypcji w kodzie? "
                     "Wyjaśnij rolę deklaracji pola z modyfikatorem i klauzuli przy metodzie, a na "
                     "koniec wskaż odpowiednik z C#."),
             max_tokens=900,
             evaluator=must_have([
                 [["handles"]],
                 [["withevents"]],
                 [["addhandler"]],
                 [["event", "zdarzen"]],
             ]),
             expect="`Private WithEvents btn As Button` + `Private Sub btn_Click(...) Handles btn.Click` "
                    "— kompilator sam dokleja obsługę zdarzenia. W C# nie ma `Handles`; robi się to "
                    "przez `btn.Click += ...`. `AddHandler`/`RemoveHandler` to ręczny odpowiednik.",
             solution="Private WithEvents btn As Button + Private Sub btn_Click(sender As Object, e As "
                      "EventArgs) Handles btn.Click. WithEvents mówi kompilatorowi, że pole ma "
                      "generować obsługę zdarzeń, Handles wskazuje zdarzenie. Ręczny odpowiednik to "
                      "AddHandler btn.Click, AddressOf btn_Click. W C# nie ma Handles — jest "
                      "btn.Click += ...."),

        Task(key="vb-pulapka-on-error", domain="vbnet", kind="text", difficulty=2,
             tags=["statyczna", "edge"],
             title="VB.NET: pułapka On Error Resume Next (VB6 vs VB.NET)",
             prompt=("Kod przeniesiony z VB6 ma instrukcję, która po każdym błędzie przechodzi do "
                     "następnej linii, i po migracji do VB.NET zachowuje się inaczej. Wyjaśnij, "
                     "dlaczego to zły mechanizm, i pokaż, jak zastąpić go strukturą obsługi błędów."),
             max_tokens=1000,
             evaluator=must_have([
                 [["on error resume next", "resume next", "on error"]],
                 [["try", "catch", "finally"]],
                 [["wyjatek", "wyjątk", "exception", "blad", "błąd"]],
                 [["ukryw", "polkni", "połyka", "ignorow", "cich", "maskow"]],
             ]),
             expect="`On Error Resume Next` połyka każdy błąd i leci dalej — program działa z "
                    "niepoprawnym stanem, a błąd znajdujesz dopiero daleko od miejsca awarii. "
                    "W .NET zamień na `Try ... Catch ex As Exception ... Finally ... End Try`, "
                    "obsługując tylko spodziewane wyjątki i logując resztę.",
             solution="Resume Next połyka wszystkie błędy i ukrywa miejsce awarii — dane są dalej "
                      "przetwarzane w niepoprawnym stanie. Zamiana: Try / Catch ex As Exception / "
                      "Finally / End Try, łapać konkretne wyjątki, resztę logować i przerywać."),

        # ================================================================ ORM
        Task(key="orm-podstawy", domain="orm", kind="text", difficulty=1,
             tags=["statyczna"],
             title="ORM: co robi i kiedy go nie używać (banalne)",
             prompt=("Czym jest ORM? Podaj dwie korzyści i dwa przypadki, w których lepiej napisać "
                     "surowy SQL."),
             max_tokens=650,
             evaluator=must_have([
                 [["mapowan", "mapuje", "obiekt", "tabel"]],
                 [["sql", "zapytan"]],
                 [["wydajn", "koszt", "n+1", "wolno"]],
                 [["raport", "agregac", "bulk", "masow", "zlozon", "złożon"]],
             ]),
             expect="ORM mapuje wiersze tabel na obiekty i generuje SQL. Korzyści: mniej boilerplate, "
                    "przenośność, migracje, bezpieczeństwo (parametry). Kiedy surowy SQL: raporty z "
                    "agregacjami i oknami, operacje masowe (bulk), trudne plany zapytań i miejsca, "
                    "gdzie ORM generuje N+1.",
             solution="ORM mapuje obiekty ↔ tabele i generuje SQL: mniej ręcznego kodu, parametryzacja, "
                      "migracje. Surowy SQL lepszy przy raportach z agregacjami, bulk-insertach i "
                      "tam, gdzie ORM robi N+1 albo generuje zły plan."),

        Task(key="orm-n-plus-one", domain="orm", kind="text", difficulty=2,
             tags=["statyczna"],
             title="ORM: problem N+1 — rozpoznanie i naprawa",
             prompt=("Zapytanie pobiera 100 zamówień, a potem dla każdego osobno jego klienta. "
                     "Jak nazywa się ten problem, jak go rozpoznać w logach i jak naprawić "
                     "(dwa sposoby)?"),
             max_tokens=1000,
             evaluator=must_have([
                 [["n+1", "n + 1"]],
                 [["lazy", "lazy loading", "leniw"]],
                 [["eager", "join", "include", "fetch", "wczytaj"]],
                 [["log", "sql", "profil", "zapytan"]],
             ]),
             expect="To N+1: 1 zapytanie o listę + N zapytań o powiązany obiekt (typowo lazy loading). "
                    "Widać to w logu SQL — setki takich samych zapytań z różnym id. Naprawa: eager "
                    "loading (`Include`/JOIN FETCH) albo projekcja w jednym zapytaniu.",
             solution="N+1: jedno zapytanie na listę i N na powiązania (lazy loading). Rozpoznanie: "
                      "profil/log SQL pokazuje powtarzalne zapytania po id. Naprawa: eager loading "
                      "(Include / JOIN FETCH) lub projekcja DTO jednym zapytaniem."),

        Task(key="orm-pulapka-identity-map", domain="orm", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="ORM: pułapka Identity Map i cache",
             prompt=("Dwa zapytania w tej samej sesji ORM zwracają dokładnie ten sam obiekt "
                     "w pamięci dla tego samego rekordu. Wyjaśnij nazwę i zasadę działania wzorca, "
                     "który za to odpowiada, dlaczego dane „nie chcą się odświeżyć”, oraz jak to "
                     "obejść punktowo (bez wyłączania całego bufora)."),
             max_tokens=1000,
             evaluator=must_have([
                 [["identity map", "mapa tozsamosci", "tozsamosci", "tożsamości"]],
                 [["cache", "kesz", "pierwszego poziomu", "first level"]],
                 [["ten sam", "ta sama instancj", "tej samej instancj", "wspoldziel"]],
                 [["refresh", "expire", "nowa sesja", "cleare", "evict", "wyczysc"]],
             ]),
             expect="Identity Map trzyma w kontekście sesji jeden obiekt na dany klucz — drugie "
                    "zapytanie zwraca tę samą instancję z cache pierwszego poziomu, więc zmiany z "
                    "bazy nie są widoczne. Obejście: `Refresh`/`Reload` encji, nowa sesja/kontekst, "
                    "`Clear`/`Expire` cache albo projekcja wartości, gdy chcesz świeże dane.",
             solution="Identity Map gwarantuje jedną instancję na id w danym kontekście; ponowne "
                      "zapytanie trafia w cache pierwszego poziomu i zwraca ten sam obiekt bez "
                      "odświeżenia. Obejście: Refresh/Reload encji, nowy kontekst, wyczyszczenie "
                      "cache encji albo projekcja wartości."),

        # =================================================== ENTITY FRAMEWORK
        Task(key="ef-podstawy", domain="entityframework", kind="text", difficulty=1,
             tags=["statyczna"],
             title="Entity Framework Core: DbContext i DbSet (banalne)",
             prompt=("Wyjaśnij rolę obiektu sesji w EF Core oraz różnicę między domyślnym trybem "
                     "pracy a jego wyłączeniem dla zapytań. Podaj metodę, która to wyłącza, i "
                     "wskaż przypadek, w którym warto jej użyć — uzasadnij kosztem pamięci."),
             max_tokens=900,
             evaluator=_ef_no_tracking,
             expect="DbContext to sesja pracy z bazą: DbSety, śledzenie zmian, transakcje, zapis "
                    "przez SaveChanges. Domyślnie encje są śledzone (ChangeTracker), a "
                    "`AsNoTracking()` wyłącza śledzenie — szybsze i lżejsze zapytania tylko do "
                    "odczytu, bez możliwości zapisu zmian przez SaveChanges.",
             solution="DbContext = jednostka pracy: DbSety, ChangeTracker, transakcje i SaveChanges. "
                      "AsNoTracking() wyłącza śledzenie zmian — używaj w zapytaniach tylko do "
                      "odczytu (szybciej, mniej pamięci, brak zapisu)."),

        Task(key="ef-migracje", domain="entityframework", kind="text", difficulty=2,
             tags=["statyczna"],
             title="EF Core: migracje i praca zespołowa",
             prompt=("Opisz polecenia EF Core do utworzenia i zastosowania migracji oraz wyjaśnij, "
                     "dlaczego migracje z dwóch gałęzi potrafią się „zderzyć” i jak temu zaradzić."),
             max_tokens=1000,
             evaluator=must_have([
                 [["add-migration", "dotnet ef migrations add"]],
                 [["database update", "dotnet ef database update"]],
                 [["snapshot", "designer", "model snapshot"]],
                 [["konflikt", "merge", "zderz", "branch", "galezi", "gałęzi"]],
             ]),
             expect="`dotnet ef migrations add Nazwa` tworzy migrację i aktualizuje snapshot modelu; "
                    "`dotnet ef database update` ją stosuje. Konflikty biorą się z pliku snapshotu i "
                    "kolejności migracji — przy pracy zespołowej warto generować migracje często i "
                    "scalać snapshot, a nie ręcznie edytować pliki migracji.",
             solution="dotnet ef migrations add Nazwa → nowa migracja + aktualizacja snapshotu. "
                      "dotnet ef database update → zastosowanie. Konflikt: dwa branche zmieniają "
                      "snapshot i numerację — scalaj często, generuj migracje tuż przed PR i nie "
                      "edytuj wygenerowanych plików ręcznie."),

        Task(key="ef-pulapka-lazy-loading", domain="entityframework", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="EF Core: pułapka serializacji encji z nawigacją",
             prompt=("API zwraca `db.Zamowienia.ToList()` i kończy się błędem serializacji albo "
                     "ogromnym JSON-em. Wyjaśnij mechanizm, który prowadzi do zapętlenia grafów "
                     "obiektów, nazwij go i podaj dwa poprawne rozwiązania (jedno po stronie "
                     "zapytania, drugie po stronie modelu odpowiedzi)."),
             max_tokens=1000,
             evaluator=must_have([
                 [["nawigacj", "navigation", "wlasciwosc nawigacyjn", "referencj"]],
                 [["cykliczn", "cycle", "petl", "pętla", "object cycle"]],
                 [["dto", "projekcj", "select"]],
                 [["ignore", "jsonignore", "references", "asnotracking", "include"]],
             ]),
             expect="Encja ma nawigację zwrotną (Zamowienie → Klient → Zamowienia), więc serializator "
                    "wpada w cykl albo dociąga cały graf (lazy loading robi N+1). Rozwiązania: "
                    "projekcja do DTO (`Select(...)`), `AsNoTracking()` + jawne `Include`, albo "
                    "wyłączenie cykli/`[JsonIgnore]` — ale najczystsze jest DTO.",
             solution="Nawigacje tworzą cykl Zamowienie→Klient→Zamowienia; serializator się zapętla "
                      "lub dociąga cały graf. Najlepiej: projekcja do DTO (Select), ewentualnie "
                      "AsNoTracking + Include, a ReferenceHandler.IgnoreCycles / [JsonIgnore] "
                      "jako obejście."),

        Task(key="ef-pulapka-tracking-zapis", domain="entityframework", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="EF Core: pułapka AsNoTracking i brak zapisu",
             prompt=("Po dodaniu `AsNoTracking()` do zapytania zmiany przestały się zapisywać. "
                     "Dlaczego? Jak poprawnie aktualizować encję w takim scenariuszu (API)?"),
             max_tokens=1000,
             # F0404: ponowne pobranie ŚLEDZONĄ ścieżką to pełnoprawne lekarstwo —
             # grupa remediów przyjmuje też wariant requery, nie tylko Update/Attach.
             evaluator=must_have([
                 [["asnotracking"]],
                 [["changetracker", "change tracker", "sledzen", "śledzen", "nie jest sledz"]],
                 [["update", "attach", "modify", "entry", "pobierz encję", "pobierz encje",
                   "pobierz ponownie", "bez asnotracking", "sledzon", "zwykł",
                   "tracking query"]],
                 [["savechanges"]],
             ]),
             expect="`AsNoTracking()` zwraca encje nieśledzone, więc ChangeTracker nie widzi zmian i "
                    "`SaveChanges()` nic nie zapisuje. W API albo użyj zapytania śledzącego dla "
                    "operacji zapisu, albo `context.Update(encja)` / `Attach` + `EntityState.Modified` "
                    "przed `SaveChanges()`.",
             solution="AsNoTracking zwraca obiekty nieśledzone — ChangeTracker nie wykryje zmian, "
                      "SaveChanges nic nie zapisze. Rozwiązanie: dla zapisu pobierz encję bez "
                      "AsNoTracking albo `context.Update(entity)` (Attach + Modified) przed SaveChanges."),

        # ========================================================== NHIBERNATE
        Task(key="nh-podstawy", domain="nhibernate", kind="text", difficulty=1,
             tags=["statyczna"],
             title="NHibernate: sesja, transakcja, ISessionFactory (banalne)",
             prompt=("Wyjaśnij rolę dwóch kluczowych obiektów NHibernate: fabryki tworzącej "
                     "połączenia i jednostki pracy. Dlaczego dwie jednostki pracy widzą inne dane "
                     "i czym jest operacja synchronizująca stan z bazą (flush)?"),
             max_tokens=650,
             evaluator=must_have([
                 [["sessionfactory"]],
                 [["session"]],
                 [["flush"]],
                 [["transakcj", "transaction"]],
                 [["cache", "pierwszego poziomu", "first level", "kontekst"]],
             ]),
             expect="ISessionFactory tworzy się raz na aplikację (ciężka, trzyma metadane i cache "
                    "drugiego poziomu). ISession to krótka jednostka pracy z cache pierwszego "
                    "poziomu — dwie sesje nie widzą swoich zmian. Flush synchronizuje stan w pamięci "
                    "z bazą (zwykle w transakcji, przed commitem).",
             solution="ISessionFactory: singleton na aplikację (metadane, cache 2. poziomu). ISession: "
                      "krótka jednostka pracy, cache 1. poziomu. Flush synchronizuje stan z bazą "
                      "i zwykle wykonuje się w transakcji przed commitem; druga sesja ma własny "
                      "cache pierwszego poziomu — stąd różnice."),

        Task(key="nh-mapowanie", domain="nhibernate", kind="text", difficulty=2,
             tags=["statyczna"],
             title="NHibernate: mapowanie i strategie pobierania",
             prompt=("Zapytanie o listę encji powoduje lawinę dodatkowych zapytań o każdą kolekcję "
                     "osobno. Wyjaśnij, skąd się bierze ten efekt (nazwij go), podaj dwa sposoby "
                     "usunięcia go (jeden w zapytaniu, drugi w mapowaniu) i wyjaśnij rolę "
                     "parametru grupującego pobieranie."),
             max_tokens=1000,
             evaluator=must_have([
                 [["fetch", "join fetch", "eager", "lazy=\"false\"", "not.lazyload"]],
                 [["batch", "batch-size", "batchsize"]],
                 [["n+1", "n + 1"]],
                 [["set", "bag", "collection", "kolekcj"]],
             ]),
             expect="1) Zapytanie: `Fetch`/`JoinFetch` (albo `FetchMany` dla kolekcji) ładuje "
                    "powiązania jednym SQL-em. 2) Mapowanie: `lazy=\"false\"` dla pojedynczych "
                    "asocjacji albo `batch-size` na kolekcji — NHibernate dociąga sąsiednie zbiory "
                    "porcjami (kilka zapytań zamiast N). Uwaga: `JoinFetch` na dwóch kolekcjach "
                    "daje iloczyn kartezjański.",
             solution="To klasyczny problem N+1. Fetch/JoinFetch w HQL albo FetchMany — jedno "
                      "zapytanie zamiast N+1. Alternatywnie "
                      "batch-size na kolekcji (dociąganie porcjami). Przy dwóch kolekcjach JoinFetch "
                      "daje produkt kartezjański — wtedy dwie osobne projekcje."),

        Task(key="nh-pulapka-session-lifecycle", domain="nhibernate", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="NHibernate: pułapka długiej sesji i LazyInitializationException",
             prompt=("Po zakończeniu jednostki pracy odwołanie do kolekcji encji rzuca wyjątek "
                     "związany z leniwym ładowaniem. Wyjaśnij mechanizm, który do tego prowadzi, "
                     "i podaj dwa poprawne rozwiązania: jedno oparte na zasięgu sesji, drugie na "
                     "wcześniejszym pobraniu danych."),
             max_tokens=1000,
             evaluator=must_have([
                 [["lazyinitialization", "lazy initialization", "leniw"]],
                 [["zamkni", "dispose", "poza sesj", "brak sesji", "zamkniet"]],
                 [["dto", "projekcj", "select", "eager", "fetch", "join"]],
                 [["request", "scope", "jedna sesj", "sesja na"]],
             ]),
             expect="Kolekcja jest leniwa — do dociągnięcia potrzebuje otwartej sesji. Po zamknięciu "
                    "sesji proxy nie ma skąd pobrać danych. Rozwiązania: jedna sesja na żądanie HTTP "
                    "(open session in view / scope), albo projekcja do DTO lub Fetch/JoinFetch, "
                    "zanim sesja zostanie zamknięta.",
             solution="LazyInitializationException to leniwe proxy bez sesji: po zamknięciu nie ma "
                      "skąd dociągnąć kolekcji. "
                      "Poprawnie: sesja na czas żądania (scope) albo wcześniejsza projekcja do DTO / "
                      "Fetch z JoinFetch — dane pobrane, zanim sesja się zamknie."),

        # ============================================================ SQLITE
        Task(key="sqlite-podstawy", sql_ordered=True, domain="sqlite", kind="sql", difficulty=1,
             title="SQLite: SELECT i typy dynamiczne (banalne)",
             prompt=("W tabeli `pracownicy(id INTEGER, imie TEXT, pensja REAL)` wypisz `imie` i "
                     "`pensja` pracowników z pensją powyżej 4000, posortowanych malejąco po pensji. "
                     "Zwróć zapytanie SQL."),
             max_tokens=300,
             sql_setup="""
CREATE TABLE pracownicy (id INTEGER PRIMARY KEY, imie TEXT, pensja REAL);
INSERT INTO pracownicy VALUES (1,'Ala',5000), (2,'Bob',3500), (3,'Cyril',4200), (4,'Granica',4000);
""",
             sql_expected=[("Ala", 5000.0), ("Cyril", 4200.0)],
             expect="SELECT imie, pensja FROM pracownicy WHERE pensja > 4000 ORDER BY pensja DESC;",
             solution="SELECT imie, pensja FROM pracownicy WHERE pensja > 4000 ORDER BY pensja DESC"),

        Task(key="sqlite-afinacja", domain="sqlite", kind="text", difficulty=2,
             tags=["statyczna"],
             title="SQLite: typy dynamiczne i afinacja (affinity)",
             prompt=("SQLite nie egzekwuje typów kolumn tak jak klasyczne bazy. Wyjaśnij, czym "
                     "jest mechanizm przypisywania typu do kolumny w SQLite, wymień jego główne "
                     "kategorie i wyjaśnij, dlaczego kolumna będąca kluczem głównym zadeklarowanym "
                     "jako liczba całkowita zachowuje się inaczej niż pozostałe. Podaj nazwy "
                     "kategorii."),
             max_tokens=900,
             evaluator=must_have([
                 [["afinit", "affinity"]],
                 [["integer", "text", "blob", "real", "numeric"]],
                 [["rowid", "alias", "autoincrement"]],
                 # „typ" sam nie wystarcza: przy dopasowaniu podciągiem trafiał w „typu"
                 # z treści zadania. Wymagamy nazwy mechanizmu, nie słowa.
                 [["dynamiczn", "dynamic", "deklaracj", "nie wymusza typu", "nie odrzuca wartości"]],
             ]),
             expect="Kolumna ma afinitet (INTEGER/TEXT/BLOB/REAL/NUMERIC), który sugeruje konwersję "
                    "przy zapisie — ale SQLite nie wymusza typu wartości. `INTEGER PRIMARY KEY` staje "
                    "się aliasem rowid (poza wyjątkami typu WITHOUT ROWID). Bez AUTOINCREMENT "
                    "usunięte największe identyfikatory mogą być ponownie użyte.",
             solution="Afinitet to preferencja typu kolumny (INTEGER, TEXT, BLOB, REAL, NUMERIC) — "
                      "SQLite próbuje konwertować, ale nie odrzuca wartości innego typu. INTEGER "
                      "PRIMARY KEY jest aliasem ukrytego rowid, więc klucz jest wydajny i unikalny."),

        Task(key="sqlite-pulapka-persystencja", domain="sqlite", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="SQLite: pułapka `:memory:` i WAL w aplikacji webowej",
             prompt=("Aplikacja otwiera ulotną bazę, która żyje tylko w obrębie procesu, i robi to "
                     "przy każdym żądaniu. Dane znikają między żądaniami. Wyjaśnij mechanizm, który "
                     "to powoduje, podaj poprawkę zapewniającą trwałość i wskaż, kiedy warto "
                     "przełączyć się na dziennik zapisu wyprzedzającego. Nazwij ten tryb dziennika."),
             max_tokens=550,
             evaluator=must_have([
                 [["memory", ":memory:", "pamiec", "pamięc"]],
                 [["nowe polaczenie", "nowe połączenie", "kazde polaczenie", "każde połączenie",
                   "per connection", "osobn"]],
                 [["app.db", "sqlite.db", "na dysku", "plik bazy", "plikow"]],
                 [["wal", "journal", "wspolbieznosc", "współbieżność", "zapis"]],
             ]),
             expect="`:memory:` jest osobną bazą na połączenie. Dla trwałości użyj pliku app.db. "
                    "Współdzielona baza pamięciowa istnieje do zamknięcia ostatniego połączenia "
                    "w tym samym procesie, nie jest trwała. WAL wspiera równoległy odczyt i zapis.",
             solution=":memory: to osobna baza dla każdego połączenia i znika po jego zamknięciu. "
                      "Dla trwałości użyj pliku bazy app.db. URI file::memory:?cache=shared "
                      "pozwala współdzielić bazę w jednym procesie tylko dopóki przynajmniej jedno "
                      "połączenie pozostaje otwarte; to nie jest trwałość. WAL "
                      "(PRAGMA journal_mode=WAL) umożliwia współbieżny odczyt i zapis."),

        Task(key="sqlite-indeksy", sql_ordered=True, domain="sqlite", kind="sql", difficulty=2,
             title="SQLite: filtr, sortowanie i LIMIT",
             prompt=("Tabela `logi(id INTEGER PRIMARY KEY, poziom TEXT, czas INTEGER)` zawiera wpisy "
                     "poziomów `INFO`, `WARN`, `ERROR`. Wypisz `id` trzech wpisów o **największym** "
                     "`czas` (bez względu na poziom), malejąco po `czas`. Zwróć zapytanie SQL."),
             max_tokens=300,
             sql_setup="""
CREATE TABLE logi (id INTEGER PRIMARY KEY, poziom TEXT, czas INTEGER);
INSERT INTO logi VALUES (1,'INFO',100), (2,'ERROR',300), (3,'ERROR',200), (4,'WARN',400), (5,'ERROR',500), (6,'INFO',600);
""",
             sql_expected=[(6,), (5,), (4,)],
             expect="SELECT id FROM logi ORDER BY czas DESC LIMIT 3;",
             solution="SELECT id FROM logi ORDER BY czas DESC LIMIT 3"),

        # ============================================================ ANDROID
        Task(key="android-cykl-zycia", domain="android", kind="text", difficulty=1,
             tags=["statyczna"],
             title="Android: cykl życia Activity (banalne)",
             prompt=("Wymień w kolejności wywołania cyklu życia Activity przy starcie aplikacji "
                     "i wyjaśnij, gdzie odtworzyć stan po obrocie ekranu."),
             max_tokens=900,
             evaluator=_activity_lifecycle_eval,
             expect="onCreate → onStart → onResume (przy starcie), potem onPause → onStop → onDestroy. "
                    "Przy obrocie Activity jest odtwarzana: stan zapisujesz w onSaveInstanceState, a "
                    "odczytujesz w onCreate/onRestoreInstanceState z Bundle.",
             solution="Start: onCreate → onStart → onResume. Zejście: onPause → onStop → onDestroy. "
                      "Obrót ekranu niszczy i tworzy Activity — stan w onSaveInstanceState(Bundle) "
                      "i odczyt w onCreate/onRestoreInstanceState."),

        Task(key="android-intent", domain="android", kind="text", difficulty=2,
             tags=["statyczna"],
             title="Android: Intent jawny vs niejawny",
             prompt=("W Androidzie jedno żądanie uruchomienia komponentu wskazuje konkretną klasę, "
                     "a inne opisuje tylko czynność do wykonania. Wyjaśnij różnicę, podaj przykład "
                     "każdego wariantu i powiedz, po co w manifeście deklaruje się dopasowanie "
                     "czynności i kategorii. Podaj nazwy obu wariantów."),
             max_tokens=900,
             evaluator=must_have([
                 [["jawn", "explicit"]],
                 [["niejawn", "implicit"]],
                 [["intent-filter", "filtr", "action", "category"]],
                 [["akcj", "action", "klasa", "class", "componentname"]],
             ]),
             expect="Jawny Intent wskazuje konkretną klasę (`Intent(this, DetailActivity::class.java)`) "
                    "— w aplikacji. Niejawny opisuje akcję (`ACTION_SEND`, `ACTION_VIEW`) i system "
                    "wybiera pasującą aplikację. `<intent-filter>` w manifeście deklaruje, na jakie "
                    "akcje/typy dana aplikacja odpowiada — bez niego niejawny Intent jej nie znajdzie.",
             solution="Jawny: konkretny komponent (klasa Activity), używany wewnątrz aplikacji. "
                      "Niejawny: akcja + dane (ACTION_VIEW z Uri), system dobiera aplikację. "
                      "intent-filter w manifeście deklaruje obsługiwane akcje — inaczej niejawny "
                      "Intent nie trafi do naszej aplikacji."),

        Task(key="android-pulapka-ui-watku", domain="android", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="Android: pułapka pracy sieciowej na wątku głównym",
             prompt=("Aplikacja rzuca `NetworkOnMainThreadException` albo ANR. Wyjaśnij, dlaczego "
                     "blokujące operacje sieciowe są tam zabronione i jak poprawnie pobrać dane "
                     "oraz pokazać je w interfejsie — opisz dwa podejścia i nazwij mechanizmy, "
                     "których używasz."),
             max_tokens=1000,
             evaluator=_android_two_io_eval,
             expect="Wątek główny obsługuje UI — blokujące I/O zawiesza rysowanie i prowadzi do ANR "
                    "(a od Honeycomb jest zakaz sieci na main thread). Poprawnie: praca w "
                    "`lifecycleScope` + `Dispatchers.IO`, a wynik w `Dispatchers.Main` (albo "
                    "klasycznie `Executor` + `runOnUiThread`).",
             solution="Main thread rysuje UI; blokujące I/O powoduje ANR i jest zabronione "
                      "(NetworkOnMainThreadException). Coroutines: lifecycleScope.launch { "
                      "withContext(Dispatchers.IO) { fetch() } } i aktualizacja w Dispatchers.Main. "
                      "Klasycznie: Executor + runOnUiThread/post."),

        Task(key="android-recyclerview", domain="android", kind="text", difficulty=2,
             tags=["statyczna"],
             title="Android: RecyclerView — adapter i ViewHolder",
             prompt=("Opisz mechanizm listy z recyklingiem widoków w Androidzie: rolę trzech "
                     "współpracujących klas (dostawcy danych, opakowania pojedynczego wiersza, "
                     "klasy decydującej o układzie). Wyjaśnij, dlaczego zastąpił starszą listę "
                     "i co robi metoda powiadamiająca o zmianie jednego elementu."),
             max_tokens=1000,
             evaluator=must_have([
                 [["adapter"]],
                 [["viewholder", "view holder"]],
                 [["layoutmanager", "layout manager"]],
                 [["recykl", "reuse", "ponown", "basen", "pool"]],
                 [["notifyitemchanged", "notifyitem", "diffutil", "odswiez"]],
             ]),
             expect="Adapter dostarcza dane i tworzy/wiąże ViewHoldery; ViewHolder trzyma referencje "
                    "do widoków jednego wiersza; LayoutManager decyduje o układzie (Linear, Grid). "
                    "RecyclerView recyklinguje widoki zamiast tworzyć nowe (ListView tego nie robił "
                    "efektywnie). `notifyItemChanged(pos)` odświeża jeden wiersz; dla całych list "
                    "lepiej DiffUtil/ListAdapter.",
             solution="Adapter: dane + onCreateViewHolder/onBindViewHolder. ViewHolder: cache widoków "
                      "wiersza. LayoutManager: układ (Linear/Grid). RecyclerView recyklinguje "
                      "sceniczne widoki — stąd nazwa. notifyItemChanged odświeża jeden element, "
                      "DiffUtil/ListAdapter aktualizuje całą listę minimalnym kosztem."),

        # =================================================== ANDROID SDK/TOOLSET
        Task(key="androidsdk-struktura", domain="androidsdk", kind="text", difficulty=2,
             tags=["statyczna"],
             title="Android SDK: struktura katalogów i poziomy API",
             prompt=("Opisz cztery główne katalogi instalacji Android SDK: ten z plikami "
                     "platformy, ten z narzędziami budowania, ten z narzędziami do urządzeń oraz "
                     "ten z narzędziami wiersza poleceń. Podaj ich nazwy. Wyjaśnij też trzy "
                     "poziomy API: kompilacji, minimalny i docelowy."),
             max_tokens=1000,
             evaluator=_android_sdk_structure,
             expect="platforms: android.jar dla każdego API. build-tools: aapt2, d8/r8, zipalign — "
                    "narzędzia budowania. platform-tools: adb, fastboot. cmdline-tools: sdkmanager, "
                    "avdmanager (cmdline-tools/<wersja>/bin). Emulator ma osobny katalog emulator/. "
                    "compileSdk = API, przeciw któremu kompilujesz; minSdk = "
                    "najstarsze wspierane urządzenie; targetSdk = API, na którym zadeklarowano "
                    "zgodność zachowania (wpływa na opt-in zmian platformy).",
             solution="platforms: android.jar per API. build-tools: aapt2, d8/r8, zipalign. "
                      "platform-tools: adb/fastboot. cmdline-tools: sdkmanager, avdmanager. "
                      "compileSdk — z czym kompilujesz, minSdk — najniższe wspierane API, "
                      "targetSdk — deklarowane zachowanie platformy."),

        Task(key="androidsdk-adb", domain="androidsdk", kind="text", difficulty=2,
             tags=["statyczna"],
             title="Android SDK: adb — instalacja i logi",
             prompt=("Podaj polecenia `adb` do: listy urządzeń, instalacji APK, uruchomienia Activity, "
                     "podglądu logów i zrzutu ekranu. Wyjaśnij, co robi `adb reverse`."),
             max_tokens=1000,
             evaluator=_android_adb_eval,
             expect="`adb devices`, `adb install app.apk`, `adb shell am start -n pakiet/.Activity`, "
                    "`adb logcat`, `adb exec-out screencap -p > ekran.png`. `adb reverse tcp:8080 "
                    "tcp:8080` sprawia, że `localhost:8080` na urządzeniu wskazuje host — przydatne "
                    "do testów lokalnego API.",
             solution="adb devices / adb install app.apk / adb shell am start -n com.app/.MainActivity / "
                      "adb logcat / adb exec-out screencap -p > screen.png. adb reverse tcp:8080 "
                      "tcp:8080 mapuje port urządzenia na host (test lokalnego backendu)."),

        Task(key="androidsdk-gradle", domain="androidsdk", kind="text", difficulty=3,
             tags=["statyczna"],
             title="Android SDK: Gradle — warianty i flavor'y",
             prompt=("W Gradle dla Androida: jak zdefiniować dwa warianty produktu (prod/dev) "
                     "z różnymi adresami API i osobnymi identyfikatorami aplikacji? Jak wstawić "
                     "stałą tylko do jednego wariantu? Wyjaśnij też różnicę między typem budowania "
                     "a wariantem produktu oraz co robi włączanie zaciemniania kodu."),
             max_tokens=1800,
             evaluator=must_have([
                 [["flavor", "productflavors", "smak"]],
                 [["buildtype", "buildtypes", "debug", "release"]],
                 [["applicationid", "suffix"]],
                 [["buildconfigfield", "resvalue", "manifestplaceholder", "placeholder"]],
                 [["minify", "proguard", "r8"]],
             ]),
             expect="productFlavors { dev { applicationIdSuffix '.dev' } prod { ... } } plus "
                    "buildConfigField/resValue/manifestPlaceholders dla adresów API. buildTypes: "
                    "debug (niezminifikowany) i release (minifyEnabled true + proguard/r8). "
                    "Wariant = flavor × buildType (np. devDebug).",
             solution="productFlavors: dev (applicationIdSuffix \".dev\") i prod; adres API przez "
                      "buildConfigField/resValue. buildTypes: debug i release z minifyEnabled true "
                      "(R8/ProGuard). Warianty to kombinacje, np. devDebug, prodRelease."),

        Task(key="androidsdk-pulapka-targetsdk", domain="androidsdk", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="Android SDK: pułapka podniesienia targetSdk",
             prompt=("Aplikacja działała stabilnie, ale po podniesieniu poziomu docelowego API "
                     "zaczęła być zabijana w tle i nie może wyświetlić komunikatu. Podaj dwie "
                     "konkretne zmiany platformy, które to sprawiły (jedna dotyczy pracy w tle, "
                     "druga wyświetlania komunikatów), i opisz, jak je obsłużyć — łącznie z "
                     "uzyskaniem zgody użytkownika."),
             max_tokens=1050,
             evaluator=must_have([
                 [["targetsdk", "target sdk"]],
                 [["uprawnien", "permission", "background", "w tle"]],
                 [["powiadomien", "notification", "post_notifications", "kanal", "kanał"]],
                 [["requestpermissions", "runtime permission", "foreground", "workmanager"]],
             ]),
             expect="Od API 33 powiadomienia wymagają runtime permission POST_NOTIFICATIONS. "
                    "Praca w tle jest ograniczana (doze, background execution limits) — trzeba użyć "
                    "WorkManager/Foreground Service i zadeklarować typ usługi; lokalizacja w tle "
                    "wymaga ACCESS_BACKGROUND_LOCATION. Podniesienie targetSdk włącza te zachowania "
                    "— trzeba je obsłużyć, zanim trafią na produkcję.",
             solution="POST_NOTIFICATIONS (API 33) to uprawnienie runtime — trzeba requestPermissions "
                      "i kanału powiadomień. Praca w tle: ograniczenia doze/background limits → "
                      "WorkManager albo foreground service z typem; lokalizacja w tle wymaga "
                      "ACCESS_BACKGROUND_LOCATION. targetSdk włącza nowe zachowania — testuj przed "
                      "wypuszczeniem."),
    ])
