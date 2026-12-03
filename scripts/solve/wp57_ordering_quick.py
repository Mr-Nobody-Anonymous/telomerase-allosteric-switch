#!/usr/bin/env python3
"""WP57 - quick ordering-cost measurement for C3/C4/C5 linkers.
TOY RUN (WP51_QUICK=1): not quotable as production measurement. Use for
ranking signal only; production measurement requires full WP51 protocol.
"""
import os, json, sys
os.environ['WP51_QUICK'] = '1'
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[2]))
# import wp51
import importlib.util, pathlib
spec = importlib.util.spec_from_file_location('wp51', pathlib.Path(__file__).resolve().parents[0]/'wp51_ordering_md.py')
wp51 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wp51)

# override linkers
wp51.LINKERS = {
    'GGSGG (C3)': 'GGSGG',
    'GSGSG (C4)': 'GSGSG',
    'PAPAP (ref)': 'PAPAP',
    'GGGGG (ref)': 'GGGGG',
}
wp51.OUT_JSON = wp51.SOLVE / 'wp57_ordering_quick.json'
wp51.OUT_CSV  = wp51.SOLVE / 'wp57_ordering_quick.csv'
wp51.OUT_MD   = wp51.SOLVE / 'WP57_ORDERING_QUICK.md'

if __name__ == '__main__':
    res = wp51.build(quick=True)
    # mark clearly
    res['wp'] = 'WP57'
    res['note'] = 'TOY RUN - not quotable. Quick ordering signal for C3/C4/C5 vs GGGGG/PAPAP refs. Production measurement requires full WP51 protocol (3 builds x 0.4ns).'
    wp51.write_outputs(res)
    wp51.report(res)
    print('WROTE', wp51.OUT_JSON)
