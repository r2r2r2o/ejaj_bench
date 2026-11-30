"""Deterministyczne własności rozróżniania gotowych nazw, nie systemu plików."""
import random

from localbench.util import unique_file_components


def test_wlasnosci_na_10000_list_fikcyjnych_slugow():
    rng = random.Random(741903)
    pool = ['a', 'A', 'b', 'B', 'a--2', 'a--3', 'A--4', 'b--2', '02', '2',
            'model', 'model--3', '', '---', 'ż', 'Ż', 'ß', 'ss']
    for _ in range(10_000):
        bases = [rng.choice(pool) for _ in range(rng.randrange(0, 25))]
        result = unique_file_components(bases)
        assert len(result) == len(bases)
        assert len({v.casefold() for v in result}) == len(result)
        assert result == unique_file_components(bases)
        seen = set()
        for base, assigned in zip(bases, result):
            key = base.casefold()
            if key not in seen:
                assert assigned == base
            else:
                assert assigned.startswith(base + '--')
                assert assigned.casefold() not in {s.casefold() for s in bases}
            seen.add(key)
