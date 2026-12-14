"""P7b: translate drop-down options and placeholders on every form page.
Option VALUES stay English (they go to the sheet); only the visible label changes.
- Countries: names come from ICU (Node Intl.DisplayNames), keys cn_<ISO>.
- Products, timelines, sub-categories, placeholders: keys op_* in tools/i18n_p7b/src.json,
  translations in tools/i18n_p7b/<lang>.txt as "key|text".
Run from the repo root:  python -X utf8 tools/i18n_p7b.py   (needs node on PATH)
"""
import json
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
I18N = ROOT / 'public' / 'assets' / 'i18n'
SRC = json.loads((ROOT / 'tools' / 'i18n_p7b' / 'src.json').read_text(encoding='utf-8'))
BY_EN = {v: k for k, v in SRC.items()}
LANGS = ['hinglish', 'en', 'hi', 'mr', 'gu', 'pa', 'bn', 'te', 'ta', 'kn', 'ml', 'ur', 'ar']
ICU = {'hinglish': 'en', 'en': 'en'}

ISO = {
 'Afghanistan': 'AF', 'Albania': 'AL', 'Algeria': 'DZ', 'Argentina': 'AR', 'Armenia': 'AM', 'Australia': 'AU',
 'Austria': 'AT', 'Azerbaijan': 'AZ', 'Bahrain': 'BH', 'Bangladesh': 'BD', 'Belarus': 'BY', 'Belgium': 'BE',
 'Bolivia': 'BO', 'Bosnia and Herzegovina': 'BA', 'Botswana': 'BW', 'Brazil': 'BR', 'Bulgaria': 'BG',
 'Cambodia': 'KH', 'Cameroon': 'CM', 'Canada': 'CA', 'Chile': 'CL', 'China': 'CN', 'Colombia': 'CO',
 'Costa Rica': 'CR', 'Croatia': 'HR', 'Cuba': 'CU', 'Cyprus': 'CY', 'Czech Republic': 'CZ', 'Denmark': 'DK',
 'Dominican Republic': 'DO', 'Ecuador': 'EC', 'Egypt': 'EG', 'El Salvador': 'SV', 'Estonia': 'EE',
 'Ethiopia': 'ET', 'Finland': 'FI', 'France': 'FR', 'Georgia': 'GE', 'Germany': 'DE', 'Ghana': 'GH',
 'Greece': 'GR', 'Guatemala': 'GT', 'Honduras': 'HN', 'Hong Kong': 'HK', 'Hungary': 'HU', 'India': 'IN',
 'Indonesia': 'ID', 'Iran': 'IR', 'Iraq': 'IQ', 'Ireland': 'IE', 'Israel': 'IL', 'Italy': 'IT',
 'Ivory Coast': 'CI', 'Jamaica': 'JM', 'Japan': 'JP', 'Jordan': 'JO', 'Kazakhstan': 'KZ', 'Kenya': 'KE',
 'Kuwait': 'KW', 'Kyrgyzstan': 'KG', 'Laos': 'LA', 'Latvia': 'LV', 'Lebanon': 'LB', 'Lithuania': 'LT',
 'Luxembourg': 'LU', 'Malaysia': 'MY', 'Maldives': 'MV', 'Mexico': 'MX', 'Moldova': 'MD', 'Mongolia': 'MN',
 'Morocco': 'MA', 'Mozambique': 'MZ', 'Myanmar': 'MM', 'Nepal': 'NP', 'Netherlands': 'NL',
 'New Zealand': 'NZ', 'Nigeria': 'NG', 'North Macedonia': 'MK', 'Norway': 'NO', 'Oman': 'OM',
 'Pakistan': 'PK', 'Panama': 'PA', 'Paraguay': 'PY', 'Peru': 'PE', 'Philippines': 'PH', 'Poland': 'PL',
 'Portugal': 'PT', 'Qatar': 'QA', 'Romania': 'RO', 'Russia': 'RU', 'Rwanda': 'RW', 'Saudi Arabia': 'SA',
 'Senegal': 'SN', 'Serbia': 'RS', 'Singapore': 'SG', 'Slovakia': 'SK', 'Slovenia': 'SI',
 'South Africa': 'ZA', 'South Korea': 'KR', 'Spain': 'ES', 'Sri Lanka': 'LK', 'Sudan': 'SD', 'Sweden': 'SE',
 'Switzerland': 'CH', 'Syria': 'SY', 'Taiwan': 'TW', 'Tanzania': 'TZ', 'Thailand': 'TH', 'Tunisia': 'TN',
 'Turkey': 'TR', 'Uganda': 'UG', 'Ukraine': 'UA', 'United Arab Emirates': 'AE', 'United Kingdom': 'GB',
 'United States': 'US', 'Uruguay': 'UY', 'Uzbekistan': 'UZ', 'Venezuela': 'VE', 'Vietnam': 'VN',
 'Yemen': 'YE', 'Zambia': 'ZM', 'Zimbabwe': 'ZW',
}

PAGES = ['list-your-business', 'leads', 'enquiry/import-export', 'enquiry/local-trade']
COUNTRY_SELECTS = ('country', 'originCountry', 'destinationCountry')


def icu_names():
    js = ('const iso=%s,langs=%s,icu=%s,out={};for(const l of langs){const d=new Intl.DisplayNames([icu[l]||l],{type:"region"});'
          'out[l]={};for(const [n,c] of Object.entries(iso))out[l][c]=(icu[l]?n:d.of(c));}console.log(JSON.stringify(out))'
          % (json.dumps(ISO), json.dumps(LANGS), json.dumps(ICU)))
    return json.loads(subprocess.run(['node', '-e', js], capture_output=True, encoding='utf-8', check=True).stdout)


def opt(m):
    attrs, text = m.group(1) or '', m.group(2)
    if 'data-t' in attrs or 'value=' in attrs:
        return m.group(0)
    if text in ISO:
        k = 'cn_' + ISO[text]
    elif text in BY_EN:
        k = BY_EN[text]
    else:
        return m.group(0)
    return f'<option value="{text.replace("&", "&amp;")}"{attrs} data-t="{k}">{text}</option>'


def ph(m):
    tag = m.group(0)
    if 'data-t-ph' in tag:
        return tag
    p = re.search(r'placeholder="([^"]*)"', tag)
    k = BY_EN.get(p.group(1)) if p else None
    return tag if not k else tag[:-1].rstrip('/').rstrip() + f' data-t-ph="{k}">'


def pages():
    for slug in PAGES:
        f = ROOT / 'public' / slug / 'index.html'
        s = f.read_text(encoding='utf-8')
        s = re.sub(r'<option((?: selected)?)>([^<]+)</option>',
                   lambda m: opt(m) if m.group(2).replace('&amp;', '&') not in ('Select',) else m.group(0), s)
        s = re.sub(r'<(?:input|textarea)\b[^>]*>', ph, s)
        f.write_text(s, encoding='utf-8', newline='\n')
    # products like "Vaccines &amp; medicines" are written escaped in the HTML
    for slug in PAGES:
        f = ROOT / 'public' / slug / 'index.html'
        s = f.read_text(encoding='utf-8')
        s = re.sub(r'<option>([^<]*&amp;[^<]*)</option>',
                   lambda m: (f'<option value="{m.group(1)}" data-t="{BY_EN[m.group(1).replace("&amp;", "&")]}">{m.group(1)}</option>'
                              if m.group(1).replace('&amp;', '&') in BY_EN else m.group(0)), s)
        f.write_text(s, encoding='utf-8', newline='\n')


def label_templates():
    # sub-category labels for forms.js; country labels for the directory filter
    f = ROOT / 'public' / 'list-your-business' / 'index.html'
    s = f.read_text(encoding='utf-8')
    cats = json.loads(re.search(r'window.CATS=(\{.*?\});</script>', s).group(1))
    subs = sorted({x for v in cats.values() for x in v})
    tpl = '<template id="subtx">' + ''.join(
        f'<i data-v="{x.replace("&", "&amp;")}" data-t="{BY_EN[x]}">{x.replace("&", "&amp;")}</i>' for x in subs) + '</template>'
    s = re.sub(r'<template id="subtx">.*?</template>\n?', '', s)
    s = s.replace('<script>window.CATS=', tpl + '\n<script>window.CATS=', 1)
    f.write_text(s, encoding='utf-8', newline='\n')

    f = ROOT / 'public' / 'directory' / 'index.html'
    s = f.read_text(encoding='utf-8')
    lyb = (ROOT / 'public' / 'list-your-business' / 'index.html').read_text(encoding='utf-8')
    catl = re.findall(r'name="category" value="([^"]*)" required><span data-t="([^"]+)">([^<]*)</span>', lyb)
    tpl = ('<template id="cntx">' + ''.join(f'<i data-v="{n}" data-t="cn_{c}">{n}</i>' for n, c in ISO.items())
           + ''.join(f'<i data-v="{v}" data-t="{k}">{t}</i>' for v, k, t in catl)
           + ''.join(f'<i data-v="{x.replace("&", "&amp;")}" data-t="{BY_EN[x]}">{x.replace("&", "&amp;")}</i>' for x in subs)
           + '</template>')
    lk = {n: f'cn_{c}' for n, c in ISO.items()}
    lk.update({v.replace('&amp;', '&'): k for v, k, t in catl})
    lk.update({x: BY_EN[x] for x in subs})
    (ROOT / 'src' / 'labelkeys.js').write_text('// generated by tools/i18n_p7b.py\nexport const LK = ' + json.dumps(lk, ensure_ascii=False, sort_keys=True) + ';\n', encoding='utf-8', newline='\n')
    s = re.sub(r'<template id="cntx">.*?</template>\n?', '', s)
    s = s.replace('<template id="tx">', tpl + '\n  <template id="tx">', 1)
    f.write_text(s, encoding='utf-8', newline='\n')


def dicts():
    names = icu_names()
    for lang in LANGS:
        p = I18N / f'{lang}.json'
        d = json.loads(p.read_text(encoding='utf-8'))
        for c, n in names[lang].items():
            d['cn_' + c] = n
        if lang == 'en':
            d.update(SRC)
        else:
            f = ROOT / 'tools' / 'i18n_p7b' / f'{lang}.txt'
            tr = dict(line.split('|', 1) for line in f.read_text(encoding='utf-8').splitlines() if line.strip())
            missing = [k for k in SRC if k not in tr]
            assert not missing, (lang, missing)
            d.update({k: tr[k].strip() for k in SRC})
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')
        print(lang, 'ok')


if __name__ == '__main__':
    pages()
    label_templates()
    dicts()
