"""P7: sub-page strings for the 10 other languages, plus form messages for all.
tools/i18n_p7/src.json = the English source strings (index order).
tools/i18n_p7/<lang>.txt = one line per string: "<index>|<translation>".
Run from the repo root:  python -X utf8 tools/i18n_p7.py
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
I18N = ROOT / 'public' / 'assets' / 'i18n'
SRC = json.loads((ROOT / 'tools' / 'i18n_p7' / 'src.json').read_text(encoding='utf-8'))
LANGS = ('mr', 'gu', 'pa', 'bn', 'te', 'ta', 'kn', 'ml', 'ur', 'ar')
HOME = ('h_', 'cat_', 'nav_', 'ft_', 'cta_', 'skip', '_')

FM = {  # form messages: (hinglish, en, hi)
 'fm_fill': ('Laal wale khaane bharo.', 'Please fill the highlighted fields.', 'कृपया लाल वाले खाने भरें।'),
 'fm_sending': ('Bhej rahe hain...', 'Sending...', 'भेज रहे हैं...'),
 'fm_rate': ('Bahut zyada try ho gaye. Thodi der baad try karo.', 'Too many submissions. Please try again later.', 'बहुत ज़्यादा कोशिशें हो गईं। थोड़ी देर बाद कोशिश करें।'),
 'fm_cfail': ('Captcha fail ho gaya. Dobara try karo.', 'Captcha failed. Please try again.', 'कैप्चा फ़ेल हो गया। दोबारा कोशिश करें।'),
 'fm_cmiss': ('Pehle captcha poora karo.', 'Please complete the captcha.', 'पहले कैप्चा पूरा करें।'),
 'fm_err': ('Kuch gadbad ho gayi. Dobara try karo.', 'Something went wrong. Please try again.', 'कुछ गड़बड़ हो गई। दोबारा कोशिश करें।'),
 'fm_net': ('Internet ki dikkat. Dobara try karo.', 'Network error. Please try again.', 'इंटरनेट की दिक्कत। दोबारा कोशिश करें।'),
}


def save(lang, d):
    (I18N / f'{lang}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')


def main():
    for i, lang in enumerate(('hinglish', 'en', 'hi')):
        d = json.loads((I18N / f'{lang}.json').read_text(encoding='utf-8'))
        d.update({k: v[i] for k, v in FM.items()})
        save(lang, d)
    en = json.loads((I18N / 'en.json').read_text(encoding='utf-8'))
    for lang in LANGS:
        f = ROOT / 'tools' / 'i18n_p7' / f'{lang}.txt'
        if not f.exists():
            print(lang, 'skipped (no file)')
            continue
        tr = {}
        for line in f.read_text(encoding='utf-8').splitlines():
            if not line.strip():
                continue
            n, t = line.split('|', 1)
            tr[int(n)] = t.strip()
        missing = [n for n in range(len(SRC)) if n not in tr]
        assert not missing, (lang, missing[:20])
        assert len(tr) == len(SRC), (lang, len(tr))
        if lang in ('ur', 'ar'):
            tr = {n: t.replace('→', '←') for n, t in tr.items()}
        by_en = {SRC[n]: tr[n] for n in tr}
        d = json.loads((I18N / f'{lang}.json').read_text(encoding='utf-8'))
        c = 0
        for k, v in en.items():
            if k.startswith(HOME) and k not in FM:
                continue
            if v in by_en:
                d[k] = by_en[v]
                c += 1
        save(lang, d)
        print(lang, c, 'keys')


main()
