"""Wybrane stagingowe evaluatory podpięte po późniejszych override'ach.

Kontrole tekstowe rozpoznają ograniczony zbiór formatów i parafraz; nie są
walidatorem semantycznym, kompilatorem C# ani środowiskiem WPF.
"""
from localbench.tasks._internal import cross_shard_review as cross
from localbench.tasks._internal import structure_review as structure
from localbench.tasks._internal import shard06_numeric as numeric
from localbench.tasks._internal import wpf_review as wpf
from localbench.tasks._internal import forms_review as forms
from localbench.tasks._internal import grpc_review as grpc
from localbench.tasks._internal import k8s_review as k8s
from localbench.tasks._internal import tools_review as tools
from localbench.tasks._internal import shard05_review as llm_review
from localbench.tasks._internal import review_semantic_guard as semantic
from localbench.tasks._internal import finding_fixes as fixes
from localbench.tasks._internal import ml_review as ml_review
from localbench.tasks._internal import logic_review as logic_review
from localbench.tasks._internal import operand_review as operand_review
from localbench.tasks._internal import streaming_review as streaming_review
from localbench.tasks._internal import deployment_review as deployment_review
from localbench.tasks._internal import command_bindings as command_bindings
from localbench.tasks._internal import main_findings_review as main_review
from localbench.tasks._internal import main_explanations as main_explanations
from localbench.tasks._internal import optional_rubric_review as optional_rubric_review
from localbench.tasks._internal import shard06_end_review as shard06_end
from localbench.tasks._internal import reasoning_end_review as reasoning_end
from localbench.tasks._internal import main_cloud_end_review as cloud_end
from localbench.tasks._internal import main_runtime_end_review as runtime_end
from localbench.tasks._internal import main_philosophy_end_review as philosophy_end


def attach(tasks):
    by_key = {t.key: t for t in tasks}
    direct = {
        'ds-zlozonosc-operacji': structure.complexity,
        'basic-fiz-jednostka-sily': cross.units,
        'ds-trie': cross.trie,
        'ds-avl-rotacja': cross.avl,
        'rozum-logika': cross.ages,
        'fiz-v-praca-przy-rozciaganiu-sprezyny': cross.spring,
        'ml-precision-recall': cross.precision_recall,
        'ds-stos-kolejka': cross.stack_queue,
        'fizyka-h-moc-a-energia': cross.power,
        'rozum-u-relacja-nieprzechodnia': cross.height,
        'rozum-v-wytarta-liczba': cross.missing_number,
        'en-reading': cross.english_cache,
        'ml-walidacja-krzyzowa': cross.cross_validation,
        'fiz-obwod-ohm': numeric.numeric('ohm'),
        'fiz-pulapka-ciezar-masa': numeric.numeric('weight'),
        'fiz-opor-przewodu': numeric.numeric('resistance'),
        'rozum-srednia': numeric.numeric('mean'),
        'k8s-deployment-yaml': deployment_review.evaluate,
        'tool-tar-archiwum': command_bindings.tar_evaluate,
        'tool-kubectl': command_bindings.kubectl_evaluate,
        'tool-curl-json': command_bindings.curl_evaluate,
        'llm-v-tool-calling': fixes.tool_choice,
        'en-v-much-many': fixes.quantifiers,
        'llm-embeddingi': fixes.embeddings,
        'llm-fine-tune-vs-rag': fixes.fine_tune_rag,
        'llm-moe': fixes.mixture_experts,
        'llm-uwaga': fixes.self_attention,
        'llm-kv-cache': fixes.kv_cache,
        'grpc-pulapka-http1': fixes.grpc_proxy,
        'wpf-datacontext': fixes.datacontext,
        'winforms-modalny': fixes.forms_modal,
        'winforms-watki-ui': fixes.forms_ui_thread,
        'basic-llm-definicja': fixes.llm_definition,
        'basic-token': fixes.token_definition,
        'rx-greedy': fixes.regex_greedy,
        'rx-flagi': fixes.regex_flags,
        'tool-ssh-klucze': fixes.ssh_keys,
        'llm-top-k-nucleus': fixes.nucleus,
    }
    wrapped = {
        'wiedza-stolice': optional_rubric_review.capital_lines,
        'wiedza-daty': optional_rubric_review.year_lines,
        'wpf-binding': wpf.wpf,
        'wpf-h-konwersja-wartosci': wpf.trigger,
        'winforms-zdarzenie-click': wpf.click,
        'winforms-v-dispose': lambda ev: forms.wrap(ev, 'dispose'),
        'winforms-v-bindinglist': lambda ev: forms.wrap(ev, 'bindinglist'),
        'winforms-u-timer-reentrancy': lambda ev: forms.wrap(ev, 'timer'),
        'winforms-h-klawiatura-enter': lambda ev: forms.wrap(ev, 'enter'),
        'wpf-v-priorytet-wiazania': lambda ev: wpf.contradiction(ev, 'priority'),
        'wpf-v-inotifypropertychanged': lambda ev: wpf.contradiction(ev, 'property'),
        'wpf-h-tryb-wiazania': lambda ev: wpf.contradiction(ev, 'context'),
        'k8s-pulapka-brak-limits': lambda ev: k8s.wrap(ev, 'qos'),
        'k8s-v-pamiec-limit': lambda ev: k8s.wrap(ev, 'memory'),
        'k8s-v-siec-miedzy-uslugami': lambda ev: k8s.wrap(ev, 'network'),
        'k8s-h-aktualizacja-przerwala': lambda ev: k8s.wrap(ev, 'rollout'),
        'grpc-h-limit-rozmiaru-komunikatu': lambda ev: grpc.wrap(ev, 'limit'),
        'grpc-v-deadline-propagacja': lambda ev: grpc.wrap(ev, 'deadline'),
        'grpc-u-backpressure-strumien': lambda _ev: grpc.flow_eval(),
        'tool-u-tar-przyrostowy': lambda ev: tools.wrap(ev, 'tar'),
        'tool-u-pipefail-kod-wyjscia': lambda ev: tools.wrap(ev, 'pipefail'),
        'rx-h-katastrofalny-backtracking': optional_rubric_review.backtracking,
        'tool-dockerfile': lambda ev: tools.wrap(ev, 'docker'),
        'tool-systemd-unit': tools.systemd,
        'grpc-proto-definicja': tools.proto,
        'llm-kontekst-okno': lambda ev: llm_review.wrap(ev, 'context'),
        'llm-lora': lambda ev: llm_review.wrap(ev, 'lora'),
        'llm-mit-apache': lambda ev: llm_review.wrap(ev, 'llama3'),
        'llm-embeddingi': lambda ev: llm_review.wrap(ev, 'cosine'),
        'fiz-v-opor-zastepczy': lambda ev: cross.scoped(ev, 'resistors'),
        'fiz-u-praca-w-ukladzie-nieinercyjnym': lambda ev: cross.scoped(ev, 'angle'),
        'rozum-v-kto-zawsze-klamie': lambda ev: cross.scoped(ev, 'island'),
        'rozum-h-ryczalt-czy-godziny': lambda ev: cross.scoped(ev, 'firms'),
        'fiz-h-masa-a-ciezar': lambda ev: cross.scoped(ev, 'balance'),
        'fiz-v-spadek-z-oporem': lambda ev: cross.scoped(ev, 'acceleration'),
        'rozum-u-trzy-etykiety': lambda ev: cross.scoped(ev, 'boxes'),
        'ds-v-amortyzowany-koszt': structure.amortized,
        'ds-h-kopiec-indeksy': lambda ev: structure.wrap(ev, 'root'),
        'ds-h-bst-degeneracja': lambda ev: structure.wrap(ev, 'bst'),
        'fiz-h-kwh-to-nie-kw': cross.require_kwh,
        'fiz-u-rakieta-relatywistyczna': lambda ev: cross.alternatives_guard(ev, 'rocket'),
        'fiz-u-dzwignia-i-praca': lambda ev: cross.alternatives_guard(ev, 'lever'),
        'fiz-v-wez-ogrodowy': lambda ev: cross.alternatives_guard(ev, 'hose'),
        'fiz-u-prad-staly-a-ogniwo': lambda ev: cross.alternatives_guard(ev, 'battery'),
        'ds-u-indeks-a-zapytania': lambda ev: semantic.guard(ev, 'index'),
        'ds-u-ranking-na-zywo': lambda ev: semantic.guard(ev, 'ranking'),
        'ds-h-tablica-mieszajaca-kolizje': lambda ev: semantic.guard(ev, 'load'),
        'dane-h-suma-a-srednia-kontrolna': main_explanations.average_null_guard,
        'wniosk-u-rozklad-nie-wynika-ze-zbioru': main_explanations.transitive_composition_guard,
        'kod-u-atomowy-zapis-wielu-plikow': main_explanations.atomic_files_guard,
        'dane-u-kpi-nie-monotoniczne': lambda ev: main_explanations.directional_fact_guard(ev, 'conversion'),
        'docker-u-warstwy-a-rozmiar': lambda ev: main_explanations.directional_fact_guard(ev, 'docker_layers'),
        'anom-h-okno-uszrednia-skok': lambda ev: main_review.guard(ev, 'latency'),
        'anomalie-v-zmiana-poziomu': lambda ev: main_review.guard(ev, 'threshold'),
        'dane-pulapka-simpson': lambda ev: main_review.guard(ev, 'simpson'),
        'java-u-rownolegly-strumien': lambda ev: main_review.guard(ev, 'parallel'),
        'grpc-rodzaje-wywolan': streaming_review.guard,
        'tool-docker-podstawy': command_bindings.docker_guard,
        'tool-umask': operand_review.umask,
        'tool-git-bisect': operand_review.bisect,
        'rozum-v-wniosek-ktory-nie-wynika': logic_review.implication_guard,
        'rozum-h-trzy-pudelka-etykiety': logic_review.boxes_guard,
        'ml-przeuczenie': ml_review.overfit_guard,
        'ml-pulapka-wyciek-danych': ml_review.leakage_guard,
    }
    for key, solution in shard06_end.REFERENCES.items():
        by_key[key].solution = solution
        by_key[key].expect = solution
    for key, kind in {
        'gcp-h-rola-podstawowa': 'editor', 'gcp-v-iam-dziedziczenie': 'inherit',
        'gcp-v-prywatne-polaczenie': 'nat', 'gcp-v-limity-kwoty': 'quotas',
        'gcp-h-klucz-konta-serwisowego': 'scope', 'kt-h-zakres-null': 'map',
        'hurtownia-u-konformowanie-wymiarow': 'grain',
    }.items():
        wrapped[key] = lambda ev, kind=kind: cloud_end.guard(ev,kind)
    for key, kind in {
        'ps-blad-terminating': 'ps_error',
        'azure-h-replikacja-a-odczyt-po-przelaczeniu': 'managed_disk',
        'wzorce-falszywy-wzorzec': 'coins', 'ps-podstawy': 'ps_files',
        'ps-v-cudzyslowy-rozszerzanie': 'ps_interpolation', 'ps-u-blad-a-terminacja': 'ps_exit',
        'powershell-h-pipeline-a-zmienna': 'ps_scalar', 'yaml-v-kotwice-merge': 'yaml_merge',
        'yaml-h-kotwica-zakres': 'yaml_scope', 'yaml-u-bezpieczne-wczytywanie': 'yaml_load',
        'yaml-v-tabulator': 'yaml_tabs', 'androidsdk-v-emulator-wolny': 'haxm',
        'androidsdk-u-cicd-podpis': 'signing',
    }.items():
        wrapped[key] = lambda ev, kind=kind: runtime_end.guard(ev,kind)
    for key, kind in {
        'anom-u-anomalia-z-agregacji':'aggregation', 'csv-v-przecinek-w-polu':'csv',
        'kod-v-strefy-czasowe-dst':'dst', 'kod-u-klucz-a-czas':'cache',
        'dane-v-przyrostowe-ladowanie-i-duplikaty':'replay',
        'dane-h-zaokraglanie-na-sumie':'vat',
    }.items():
        wrapped[key] = lambda ev, kind=kind: main_explanations.historical_claim_guard(ev,kind)
    by_key['wzorce-falszywy-wzorzec'].solution += (' Dwadzieścia rzutów może jednak wykryć silne odstępstwo: '
        'dla z góry ustalonego testu 20 orłów ma pod uczciwą monetą prawdopodobieństwo 1/1048576.')
    for key, kind in {
        'log-paradoks-stos':'sorites', 'fil-u-paradoks-postepu':'sorites',
        'fil-h-rozum-kant':'kant', 'fil-v-problem-zla':'evil', 'fil-v-wolna-wola':'will',
    }.items():
        wrapped[key] = lambda ev, kind=kind: philosophy_end.guard(ev,kind)
    for key, kind in {
        'postgres-v-read-committed-i-niepowtarzalny-odczyt': 'locks',
        'postgres-h-indeks-nieuzywany': 'cast',
    }.items():
        wrapped[key] = lambda ev, kind=kind: main_explanations.postgres_history_guard(ev,kind)
    by_key['rozum-ciag'].solution = ('Następna: 42\nUzasadnienie: kolejne wyrazy mają postać n*(n+1), '
        'więc szósty to 6·7 = 42; różnice 4, 6, 8, 10, 12 rosną o dwa.')
    for key, kind in {
        'rozum-ciag': 'sequence', 'rozum-pulapka-ilosc-krokow': 'cake',
        'rozum-pulapka-wiek': 'age', 'rozum-u-trzej-swiadkowie': 'witness',
        'rozum-u-paradoks-ktory-nie-jest-paradoksem': 'sampling',
    }.items():
        wrapped[key] = lambda ev, kind=kind: reasoning_end.guard(ev,kind)
    by_key['ml-u-niezbalansowane-klasy'].title = 'ML: 99% dokładności przy niezbalansowanych klasach (U)'
    by_key['soap-pulapka-document-literal'].prompt = (
        'Wyjaśnij różnicę WSDL style document i rpc oraz niezależną oś use literal i encoded. '
        'Porównaj document/literal z rpc/encoded i wskaż rolę XSD i WS-I Basic Profile; '
        'czy rpc/literal jest możliwą alternatywą?'
    )
    for key, kind in {
        'ml-u-niezbalansowane-klasy': 'fraud', 'soap-podstawy': 'soap_basic',
        'soap-pulapka-document-literal': 'soap_style', 'soap-v-bezpieczenstwo-podpis': 'signature',
        'webforms-cykl-zycia': 'lifecycle', 'webforms-pulapka-isenpostback': 'postback',
        'webforms-h-przycisk-wielokrotny': 'token', 'ml-v-selekcja-cech': 'features',
        'soap-u-utrzymanie-kontraktu': 'contract', 'soap-v-wsdl-niezgodny': 'wsdl',
        'webforms-h-viewstate-wielokrotnosc': 'viewstate',
    }.items():
        wrapped[key] = lambda ev, kind=kind: shard06_end.wrap(ev, kind)
    for key, evaluator in direct.items():
        by_key[key].evaluator = evaluator
    for key, wrap in wrapped.items():
        task = by_key[key]
        task.evaluator = wrap(task.evaluator)
