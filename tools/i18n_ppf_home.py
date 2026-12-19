"""Home-page strings for the Poultry Processing Flow card (hinglish/en/hi; other languages fall back to en)."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
S = {
 'h_app_processing': ('Chicken processing, cutting aur packing plant ke liye software', 'Software for chicken processing, cutting and packing plants', 'चिकन प्रोसेसिंग, कटिंग और पैकिंग प्लांट के लिए सॉफ़्टवेयर'),
 'h_ppf_platform': ('Windows desktop (Growth aur Full Control mein mobile apps)', 'Windows desktop (mobile apps in Growth and Full Control)', 'Windows डेस्कटॉप (Growth और Full Control में मोबाइल ऐप)'),
 'h_trial15': ('15 din free trial — koi payment nahi', '15-day free trial, no payment', '15 दिन फ़्री ट्रायल — कोई पेमेंट नहीं'),
 'h_view_plans': ('Plans dekho', 'View plans', 'प्लान देखें'),
}
for i, lang in enumerate(('hinglish', 'en', 'hi')):
    p = ROOT / 'public' / 'assets' / 'i18n' / f'{lang}.json'
    d = json.loads(p.read_text(encoding='utf-8'))
    d.update({k: v[i] for k, v in S.items()})
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')
print('ok', len(S))
