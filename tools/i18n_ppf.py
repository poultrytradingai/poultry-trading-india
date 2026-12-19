"""Merge Poultry Processing Flow strings into the 10 extra languages.

tools/i18n_ppf/src.json: unique English strings, key -> string index, and keys that reuse an existing
translation (same English text). tools/i18n_ppf/<lang>.txt: "index|text" lines (machine-drafted by Claude).
Run from the repo root after gen_software.py:  python -X utf8 tools/i18n_ppf.py
"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = json.loads((ROOT / 'tools' / 'i18n_ppf' / 'src.json').read_text(encoding='utf-8'))
for lang in ('mr', 'gu', 'pa', 'bn', 'te', 'ta', 'kn', 'ml', 'ur', 'ar'):
    tr = {}
    for line in (ROOT / 'tools' / 'i18n_ppf' / f'{lang}.txt').read_text(encoding='utf-8').splitlines():
        if line.strip():
            i, t = line.split('|', 1)
            tr[int(i)] = t.strip()
    missing = [i for i in range(len(SRC['strings'])) if i not in tr]
    assert not missing, (lang, missing)
    p = ROOT / 'public' / 'assets' / 'i18n' / f'{lang}.json'
    d = json.loads(p.read_text(encoding='utf-8'))
    for k, i in SRC['keys'].items():
        d[k] = tr[i]
    for k, other in SRC['reuse'].items():
        d[k] = d[other]
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')
    print(lang, len(d))
