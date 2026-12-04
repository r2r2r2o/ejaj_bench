#!/usr/bin/env python3
"""Odtwórz sondy pilotażu lub wyeksportuj pakiet do niezależnego przeglądu.

Nie odpytuje modelu ani nie dopuszcza zadań do rdzenia. Tryb isolated wykonuje
wyłącznie jawnie podany zestaw i wymaga zweryfikowanej izolacji.
"""
from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
import json
from math import isfinite
from pathlib import Path
import platform
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from localbench.infra import is_infra_error  # noqa: E402
from localbench.quality import _evaluate  # noqa: E402
from localbench.sandbox import exec_policy, unsafe_exec_enabled  # noqa: E402
from localbench.scoring import PASS_THRESHOLD, effective_score  # noqa: E402
from localbench.tasks import build_user_prompt, get_task  # noqa: E402
from localbench.v3.execution import execution_requirement  # noqa: E402
from localbench.v3.reference import reference_solution  # noqa: E402


def require(condition, message):
    if not condition:
        raise ValueError(message)


def _check_selection(cards, expected_sha, selection_payload):
    require(selection_payload is not None, 'Wymagany plik wyboru (--selection)')
    require(sha256(selection_payload).hexdigest() == expected_sha, 'Niezgodny odcisk pliku wyboru')
    selection = json.loads(selection_payload)
    require(selection['schema'] == 'localbench-core-pilot-selection-v1'
            and selection['scope'] == 'review_candidate', 'Nieobsługiwany plik wyboru')
    planned = {(group['stratum'], row['key']) for group in selection['groups'] for row in group['tasks']}
    require(sum(len(group['tasks']) for group in selection['groups']) == len(planned) == 25,
            'Oczekiwano 25 różnych pozycji w pliku wyboru')
    require({(c['stratum'], c['key']) for c in cards} == planned, 'Karty nie odpowiadają plikowi wyboru')


def bind(document, allowed_changes: frozenset[str] = frozenset(), *,
         selection_payload: bytes | None = None):
    """Sprawdź cały zestaw przed oceną choćby jednej odpowiedzi."""
    schema = document['schema']
    require(schema in ('localbench-core-pilot-v1', 'localbench-core-pilot-v2'), 'Nieobsługiwany schemat')
    require(document['scope'] == 'review_candidate', 'To nie jest lista dopuszczeń')
    expanded = schema == 'localbench-core-pilot-v2'
    task_count = 25 if expanded else 24
    cards = document['cards']
    require(len(cards) == len({c['key'] for c in cards}) == task_count, f'Oczekiwano {task_count} kluczy')
    group_sizes = Counter(c['stratum'] for c in cards)
    require(sorted(group_sizes.values()) == ([4] * 5 + [5] if expanded else [4] * 6),
            'Niepoprawne liczebności sześciu przekrojów')
    if expanded:
        _check_selection(cards, document['selection_sha256'], selection_payload)
    else:
        require(selection_payload is None, 'Pilotaż v1 nie korzysta z osobnego pliku wyboru')
    bound = []
    changed = {}
    for card in cards:
        key = card['key']
        task = get_task(key)
        if task is None:
            raise ValueError(f'{key}: nieznany klucz')
        actual = (task.domain, task.level, task.lang, task.kind, execution_requirement(task),
                  task.system)
        frozen = tuple(card[k] for k in ('domain', 'level', 'language', 'kind', 'execution',
                                         'system'))
        require(actual == frozen, f'{key}: zmieniły się metadane lub prompt systemowy')
        prompt_changed = card['prompt'] != build_user_prompt(task)
        require(not prompt_changed or key in allowed_changes, f'{key}: zmienił się kontrakt zadania')
        cases = card['cases']
        require(len(cases) == len({c['id'] for c in cases}) == len({c['answer'] for c in cases}) == 7,
                f'{key}: oczekiwano siedmiu różnych przypadków')
        require(all(isinstance(c['answer'], str) and c['answer'].strip() for c in cases),
                f'{key}: pusta lub niepoprawna odpowiedź')
        refs = [c for c in cases if c['family'] == 'reference']
        alts = [c for c in cases if c['family'] == 'correct_alternative']
        require(len(refs) == 1 and len(alts) == 2, f'{key}: wzorzec lub alternatywy')
        reference = reference_solution(task)
        require(bool(reference), f'{key}: nie ma aktualnego wzorca')
        reference_changed = refs[0]['answer'] != reference
        require(not reference_changed or key in allowed_changes, f'{key}: zmienił się wzorzec')
        require(all(c['expected'] in ({'full'} if c in refs + alts else {'zero', 'below_pass'})
                    for c in cases), f'{key}: niepoprawne oczekiwanie')
        bound.append((card, task))
        if prompt_changed or reference_changed:
            changed[key] = {'prompt_changed': prompt_changed, 'reference_changed': reference_changed}
    require(set(changed) == set(allowed_changes),
            f'Zbędna zgoda na zmianę kontraktu: {sorted(set(allowed_changes) - set(changed))}')
    return bound, changed


def review_pack(bound, mode):
    rows = []
    for card, _ in bound:
        row = {k: card[k] for k in ('key', 'system', 'prompt')}
        if mode == 'answers':
            # Stabilna kolejność bez etykiet, które zdradzają oczekiwaną ocenę.
            cases = [dict(id=sha256(f"{card['key']}:{c['id']}".encode()).hexdigest()[:16],
                          answer=c['answer']) for c in card['cases']]
            row['answers'] = sorted(cases, key=lambda c: c['id'])
        rows.append(row)
    return {'mode': mode, 'cards': rows}


def grade(task, answer):
    try:
        raw, detail = _evaluate(task, answer)
    except Exception as exc:
        if not is_infra_error(exc):
            raise
        return {'status': 'infrastructure', 'detail': str(exc)}
    require(isfinite(raw) and 0 <= raw <= 1, f'{task.key}: ocena poza zakresem')
    return dict(raw_score=raw, meets_pass_threshold=raw >= PASS_THRESHOLD,
                counted_points=effective_score(raw, task.level), detail=detail)


def _unique_summary(rows):
    # When one payload has different expectations, never conceal a mismatch.
    severity = {'not_attempted': 0, 'met': 1, 'mismatch': 2, 'infrastructure': 3}
    by_answer = {}
    for row in rows:
        key = (row['key'], row['answer_sha256'])
        status = row['status']
        if key not in by_answer or severity[status] > severity[by_answer[key]]:
            by_answer[key] = status
    return dict(Counter(by_answer.values()))


def replay(bound, mode, changed):
    require(not unsafe_exec_enabled(), 'Wyłącz LOCALBENCH_UNSAFE_EXEC')
    policy = exec_policy()
    if mode == 'isolated':
        require(policy['mode'] == 'isolated' and not policy['unsafe_override'], policy['reason'])
    rows = []
    for card, task in bound:
        cache = {}
        primary = {}
        skip = mode == 'static' and card['execution'] != 'none'

        def replay_answer(answer, expected):
            if answer not in cache:
                cache[answer] = {'answer_sha256': sha256(answer.encode('utf-8')).hexdigest()}
                cache[answer].update({'status': 'not_attempted'} if skip else grade(task, answer))
            result = cache[answer].copy()
            if 'raw_score' in result:
                raw = result['raw_score']
                met = {'full': raw == 1, 'zero': raw == 0, 'below_pass': raw < PASS_THRESHOLD}
                result['status'] = 'met' if met[expected] else 'mismatch'
            return result

        for case in card['cases']:
            answer = case['answer']
            replaced = (case['family'] == 'reference'
                        and changed.get(task.key, {}).get('reference_changed'))
            if replaced:
                answer = reference_solution(task)
            row = {'key': card['key'], 'id': case['id'], **replay_answer(answer, case['expected'])}
            if answer in primary:
                row['alias_of'] = primary[answer]
            else:
                primary[answer] = case['id']
            if replaced:
                row['frozen_reference'] = replay_answer(case['answer'], case['expected'])
            rows.append(row)
    unique = _unique_summary(rows)
    report = {'mode': mode, 'python': platform.python_version(), 'system': platform.system(),
              'execution_policy': policy['mode'], 'pass_threshold': PASS_THRESHOLD,
              'summary': dict(Counter(r['status'] for r in rows)), 'cases': rows,
              'row_count': len(rows), 'unique_answer_count': sum(unique.values()),
              'unique_summary': unique}
    if changed:
        report['contract_changes'] = changed
        report['frozen_summary'] = dict(Counter(
            r.get('frozen_reference', r)['status'] for r in rows
        ))
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path, help='karty pilotażu JSON')
    parser.add_argument('--selection', type=Path, help='zamrożony plik wyboru dla kart v2')
    parser.add_argument('--out', required=True, type=Path, help='nowy plik JSON')
    parser.add_argument('--mode', choices=('prompts', 'answers', 'static', 'isolated'),
                        default='static')
    parser.add_argument('--allow-contract-change', action='append', default=[], metavar='KLUCZ',
                        help='jawnie dopuść zmieniony prompt lub wzorzec tego zadania (tylko replay)')
    args = parser.parse_args()
    try:
        require(not args.out.exists(), 'Plik wyjściowy już istnieje')
        payload = args.input.read_bytes()
        allowed = frozenset(args.allow_contract_change)
        require(len(allowed) == len(args.allow_contract_change), 'Powtórzony klucz zgody na zmianę')
        require(not allowed or args.mode in ('static', 'isolated'), 'Eksport wymaga zamrożonego kontraktu')
        selection_payload = args.selection.read_bytes() if args.selection else None
        bound, changed = bind(json.loads(payload), allowed, selection_payload=selection_payload)
        if args.mode in ('prompts', 'answers'):
            result = review_pack(bound, args.mode)
        else:
            result = replay(bound, args.mode, changed)
        result['input_sha256'] = sha256(payload).hexdigest()
        with args.out.open('x', encoding='utf-8', newline='\n') as handle:
            json.dump(result, handle, ensure_ascii=False, indent=2, allow_nan=False)
            handle.write('\n')
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'BŁĄD: {exc}', file=sys.stderr)
        return 2
    if 'cards' in result:
        print(json.dumps({'cards': len(result['cards'])}))
        return 0
    fields = ('row_count', 'summary', 'unique_answer_count', 'unique_summary', 'frozen_summary')
    print(json.dumps({key: result[key] for key in fields if key in result}))
    counts = result['summary']
    frozen_counts = result.get('frozen_summary', {})
    return int(any(c.get('mismatch') or c.get('infrastructure') for c in (counts, frozen_counts)))


if __name__ == '__main__':
    raise SystemExit(main())
