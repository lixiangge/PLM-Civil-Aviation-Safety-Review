"""Reproduce the sample and the unweighted Cohen's kappa estimates in Section 2.3."""
import csv
from pathlib import Path
import random
import numpy as np

ROOT = Path(__file__).resolve().parent
SEED = 20261215
REPLICATES = 100_000
VARIABLES = {
    'context': ('Reports', 'Human factors', 'ATC', 'Maintenance', 'Procedures'),
    'route': ('Encoder', 'Generative', 'Hybrid'),
}

def read_rows(filename):
    with (ROOT / filename).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def get_pairs():
    frame = read_rows('S4a_sampling_frame.csv')
    pairs = sorted(read_rows('S4b_paired_ratings.csv'), key=lambda item: item['sample_id'])
    assert len(frame) == len({x['study_id'] for x in frame}) == 123
    assert len(pairs) == 30
    assert [int(x['table_A1_order']) for x in frame] == list(range(1,124))
    draw = random.Random(SEED).sample(frame, 30)
    assert sum(bool(x['sample_id']) for x in frame) == 30
    for j, (item, row) in enumerate(zip(draw, pairs), 1):
        assert row['sample_id'] == item['sample_id'] == f'C{j:02d}'
        assert item['study_id'] == row['study_id']
    return pairs

def agreement(a, b, k):
    # The last axis is the study axis. Keep both observations of each study paired.
    n = a.shape[-1]
    same = (a == b).sum(axis=-1)
    pe_num = sum((a == i).sum(axis=-1) * (b == i).sum(axis=-1) for i in range(k))
    if np.any(pe_num == n*n):
        raise ValueError('A sample has no variation and kappa is undefined.')
    return same, pe_num / (n*n), (same*n - pe_num) / (n*n - pe_num)

def main():
    pairs = get_pairs()
    n = len(pairs)
    rng = np.random.default_rng(SEED)
    idx = rng.integers(0, n, (REPLICATES, n))
    print('Sampling frame and 30 sampled study IDs verified.')
    for var, labels in VARIABLES.items():
        a, b = [np.array([labels.index(p[var+'_'+coder]) for p in pairs])
                for coder in ('A', 'B')]
        same, pe, kappa = agreement(a, b, len(labels))
        boot = agreement(a[idx], b[idx], len(labels))[2]
        low, high = np.quantile(boot, [0.025, 0.975], method='linear')
        matrix = np.zeros((len(labels), len(labels)), dtype=int)
        np.add.at(matrix, (a,b), 1)
        print(f'\n{var}: {same}/{n} ({same/n:.1%}), expected agreement {pe:.4%}')
        print(f'Unweighted kappa {kappa:.6f}, 95% percentile CI [{low:.6f}, {high:.6f}]')
        print('A rows, B columns:', ', '.join(labels))
        print(matrix)
        print('Disagreements:', ', '.join(pairs[i]['sample_id'] for i in np.flatnonzero(a!=b)))

if __name__ == '__main__':
    main()
