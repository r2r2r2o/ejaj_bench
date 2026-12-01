"""Migawka WSL nie miesza starego indeksu z niekompletnym runtime v3."""
import subprocess

from tools.uruchom_wsl import source_files


def test_source_files_wsl_dobiera_kod_v3_bez_artefaktow(tmp_path):
    runtime = (
        'localbench/v3/__init__.py', 'localbench/v3/spec.py', 'localbench/v3/config.py',
        'localbench/cli_types.py', 'localbench/quality_deps.py',
        'localbench/result_reader.py', 'localbench/resume_coverage.py',
        'localbench/score_audit.py',
        'localbench/answer_fields.py', 'localbench/grader_preflight.py',
        'manifest/task-spec-v3.json',
    )
    artifacts = ('implementacja_v3/kolejka.json', 'results/wsl/bench-synthetic.json',
                 'localbench/v3/proba.log', 'tools/audits/checkpoint_audit.py', 'nieznany.py')
    subprocess.run(['git', 'init', '-q', str(tmp_path)], check=True)
    for name in (*runtime, *artifacts, 'localbench/cli.py'):
        target = tmp_path / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text('', encoding='utf-8')
    subprocess.run(['git', 'add', '--', 'localbench/cli.py'], cwd=tmp_path, check=True)
    assert source_files(tmp_path, []) == sorted((*runtime, 'localbench/cli.py'))
    # Nawet omyłkowe dodanie archiwum do indeksu nie czyni go kodem źródłowym.
    subprocess.run(['git', 'add', '--', 'implementacja_v3/kolejka.json'], cwd=tmp_path, check=True)
    assert source_files(tmp_path, []) == sorted((*runtime, 'localbench/cli.py'))
