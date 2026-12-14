"""Verify the bundle and recount outcomes from case histories, Python 3.10+."""
import csv
import hashlib
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check(ok, msg):
    if not ok:
        raise SystemExit("Mismatch in " + msg)


def main():
    for line in (ROOT / 'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
        digest, path = line.split('  ', 1)
        check(hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest, path)
    for name in ('cases.csv', 'summary.csv', 'examples.json'):
        check((ROOT / 'results' / name).read_bytes() == (ROOT / 'rerun' / name).read_bytes(), name)
    with (ROOT / 'rerun' / 'cases.csv').open(encoding='utf-8-sig', newline='') as f:
        all_rows = list(csv.DictReader(f))
    check(len(all_rows) == 288, 'record count')
    keys = ('schedule', 'intent', 'proof', 'receipt')
    expected = set(product(('prior','late','never'),('retry','new'),('verified','missing'),('arrives','silent')))
    for name, reference in {'reset':(8,0,0), 'hold':(0,10,2), 'strict':(0,5,2), 'allow_unknown':(4,0,1)}.items():
        part = [r for r in all_rows if r['context']=='replace' and r['policy']==name]
        check(len(part)==24 and {tuple(r[k] for k in keys) for r in part}==expected, name + ' design')
        groups = [[], [], []]
        for r in part:
            old, new = r['old_effect_at'], r['candidate_effect_at']
            check(old == {'prior':'1', 'late':'4', 'never':''}[r['schedule']], 'original time')
            check(new in ('', '3', '6'), 'candidate time')
            category = 1 if r['intent']=='new' else (0 if old else 2)
            groups[category].append(bool(new) if category==0 else not new)
        den = tuple(map(len,groups))
        num = tuple(map(sum,groups))
        check(den==(8,12,4) and num==reference, name)
        print(name, '  '.join(f'{a}/{b}' for a,b in zip(num,den)))
    print('PASS. Three byte matches. Columns: duplicates, missed independent requests, missed retries.')


if __name__ == '__main__':
    main()
