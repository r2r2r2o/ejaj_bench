"""Frozen replay identities and lookup of the original, versioned inputs."""
import hashlib
import json
from functools import cache
from pathlib import Path, PurePosixPath

from fixture_paths import FIXTURES, TEST_DATA

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ('finding', 'task', 'label', 'answer_sha256')


@cache
def _read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


REPLAY_ROWS = _read_json(TEST_DATA / 'replay63-index.json')['rows']


def identity(row):
    return tuple(row[field] for field in FIELDS)


def replay_fixture_path(filename: str) -> Path:
    """Zachowuje ścieżkę w zamrożonym indeksie, ale czyta przeniesiony plik."""
    path = PurePosixPath(filename)
    if path.parent != PurePosixPath('tests') or path.suffix != '.json':
        raise ValueError(f'Niepoprawna ścieżka w indeksie replay: {filename!r}')
    return FIXTURES / path.name


def exact_payload(row):
    matches = set()
    for filename in row['fixtures']:
        for case in _read_json(replay_fixture_path(filename)):
            answer = case.get('answer')
            if (case.get('key') == row['task'] and case.get('label') == row['label']
                    and isinstance(answer, str)
                    and hashlib.sha256(answer.encode('utf-8')).hexdigest() == row['answer_sha256']):
                matches.add(answer)
    assert len(matches) == 1, f'Brak jednoznacznego fixture dla {identity(row)}'
    return matches.pop()
