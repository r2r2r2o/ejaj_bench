"""Kontrakt 65 kluczy z raportu: wzorce i dokładne echo pytania.

To nie jest replay oryginalnych payloadów, ani dowód poprawności oceny.
"""
import shutil
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.sandbox import require_host_isolation

KEYS = ('linux-xargs', 'linux-edge-quoting', 'linux-potok', 'linux-edge-exit-code', 'linux-h-priorytet-przekierowan', 'linux-chmod', 'linux-procesy', 'linux-ps-stdout', 'linux-grep-rygory', 'linux-grep-c', 'linux-awk-sum', 'linux-systemd', 'linux-bash-real-sum', 'linux-bash-real-rename', 'linux-bash-real-parse', 'linux-awk-suma', 'linux-sed-zamiana', 'linux-sort-top3', 'js-closure', 'js-async-await', 'js-nullish', 'js-json-clone', 'edge-falsy-zero', 'js-array-metody', 'js-flatten', 'js-debounce', 'js-pulapka-parseint', 'js-v-null-a-undefined', 'msbuild-dotnet-cli', 'msbuild-target', 'msbuild-config', 'msbuild-directory-build', 'msbuild-v-przyrostowosc-budowania', 'msbuild-h-copy-to-output', 'nuget-h-transitive-a-pin', 'nuget-h-konflikt-wersji', 'nuget-v-central-package', 'aws-cli-s3', 'aws-cli-cloudwatch', 'aws-lambda-limit', 'aws-u-odpornosc-na-awarie', 'aws-v-sqs-widocznosc', 'aws-v-s3-spójność', 'aws-h-budzet-vs-blokada', 'nhibernate-h-sesja-a-lazy', 'nh-v-mapowanie-dziedziczenia', 'nh-u-bufor-i-transakcje', 'prob-u-oczekiwanie-warunkowe', 'prob-v-korelacja-trzech-zmiennych', 'prob-v-wariancja-iloczynu', 'u-top-monty-hall', 'prob-h-paradoks-symulacji', 'prob-h-oczekiwana-liczba-prob', 'prob-u-oczekiwana-a-mediana-skosny', 'prob-u-warunkowanie-na-zdarzeniu-ktore-nie-zaszkodzilo', 'prob-h-paradoks-dwoch-kopert', 'prob-u-rozklad-sumy', 'probabilistyka-h-powrot-do-poczatku', 'olap-h-rollup-vs-cube', 'olap-v-filtr-przed-agregacja', 'olap-h-drill-through', 'olap-u-semi-additive', 'olap-v-grupowanie-po-null', 'olap-u-współczynnik-u-dynamiczny', 'olap-h-wymiar-powolnie-zmienny')

@pytest.mark.parametrize('key', KEYS)
def test_reference_on_active_registry(key):
    task=get_task(key)
    if getattr(task.evaluator,'requires_exec',False):
        if require_host_isolation():
            pytest.skip('brak izolacji')
        if key.startswith('js-') and not shutil.which('node'):
            pytest.skip('brak node')
        if key.startswith('linux-') and not shutil.which('bash'):
            pytest.skip('brak Bash')
    score,detail=_evaluate(task,task.solution or task.expect or '')
    assert score==1,(key,detail)

@pytest.mark.parametrize('key', KEYS)
def test_static_exact_prompt_and_refusal_are_not_answers(key):
    task=get_task(key)
    if getattr(task.evaluator,'requires_exec',False):
        pytest.skip('nie wykonujemy promptu jako skryptu')
    assert _evaluate(task,task.prompt)[0] < .5, key
    assert _evaluate(task,'Nie wiem.')[0] == 0, key
