"""Build the software-page screenshots (WebP) from the apps' help sources.

Sources (on this machine):
  Trader Flow   C:/Users/LENOVO/PTF-Help-Source/t1/shots/*.jpg       (desktop, one set)
  Retailer Flow C:/Users/LENOVO/poultry-retailer-flow/assets/help/*.jpg (phone, Hinglish only)
  Farmer Flow   C:/Users/LENOVO/poultry-farmer-flow/tools/help/raw/<lang>/*.png (phone, 4 languages)
Output: public/assets/screens/{ptf,prf,pff/<lang>}/<name>.webp
Existing public/assets/screens/trader-*.webp (live site) are kept as they are.

Run from the repo root:  python tools/build_screens.py
"""
import pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'public' / 'assets' / 'screens'
HOME = pathlib.Path('C:/Users/LENOVO')

PTF = ['t1-dash', 't2-le1', 't2-pm', 't3-ex1', 't4-r1', 't4-s1']
PRF = ['s_bikri_01', 's_bikri_06', 's_bikri_09', 'o_khata_02', 'o_rate_02', 'o_reports_03', 'o_staff_02',
       's_hisaab_03', 's_kaati_03', 's_kharidi_05', 's_udhaar_03']
PFF = ['o_batch_01', 'o_batch_02', 'o_dawa_02', 'o_report_02', 's_bikri_03', 's_daana_03', 's_din_02',
       's_jaanch_02', 's_mare_02', 's_paani_02', 's_wazan_03']
PFF_LANGS = ['hinglish', 'hi', 'en', 'mr']


def save(src, dst, width, quality=82):
    im = Image.open(src).convert('RGB')
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    dst.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst, 'WEBP', quality=quality, method=6)
    return im.size


sizes = {}
for n in PTF:
    sizes[f'ptf/{n}'] = save(HOME / 'PTF-Help-Source/t1/shots' / f'{n}.jpg', OUT / 'ptf' / f'{n}.webp', 1200)
for n in PRF:
    sizes[f'prf/{n}'] = save(HOME / 'poultry-retailer-flow/assets/help' / f'{n}.jpg', OUT / 'prf' / f'{n}.webp', 400)
for lang in PFF_LANGS:
    for n in PFF:
        sizes[f'pff/{lang}/{n}'] = save(HOME / 'poultry-farmer-flow/tools/help/raw' / lang / f'{n}.png', OUT / 'pff' / lang / f'{n}.webp', 400)
total = sum(p.stat().st_size for p in OUT.rglob('*.webp'))
print(len(sizes), 'images written;', round(total / 1024), 'KB in public/assets/screens')
for k in ('ptf/t1-dash', 'prf/s_bikri_01', 'pff/hinglish/o_batch_01'):
    print(k, sizes[k])
