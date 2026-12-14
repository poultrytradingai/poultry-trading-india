"""P6: restyle privacy, terms, software-terms, grievance and contact (option G).
Legal text comes from main (git show) so the script can be re-run safely.
Run from the repo root:  python -X utf8 tools/gen_legal.py  then  python tools/apply_partials.py
"""
import json
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
LEGAL_V = 3
UPD = 'lg_upd'

PAGES = {
    'privacy': 'lg_privacy',
    'terms': 'lg_terms',
    'software-terms': 'lg_swterms',
    'grievance': 'lg_griev',
}

# Fixes to the software terms so they match the confirmed plans (2026-12-14).
SW_FIX = [
    ('Last updated: 25 November 2026', 'Last updated: 14 December 2026'),
    ('including Poultry Trader Flow and, when released, Poultry Retailer Flow and Poultry Farmer Flow,',
     'including Poultry Trader Flow, Poultry Retailer Flow and Poultry Farmer Flow,'),
    ('<p>A 15-day free trial may be offered. At the end of the trial you need a paid licence to keep using the Software.</p>',
     '<p>A free trial may be offered: 15 days for Poultry Trader Flow and 30 days for Poultry Retailer Flow and Poultry Farmer Flow. No payment is needed for the trial. At the end of the trial you need a paid licence to keep using the Software.</p>'),
    ('<li>Plans: Starter Desktop, Growth (desktop plus mobile reports) and Pro (desktop plus mobile data entry), at the prices shown on the product page.</li>',
     '<li>Plans and prices are shown on each product page (for example Desktop Only, Mobile Only, Growth and Full Control). The plan price is a one-time licence fee.</li>'),
    ('<li>Software updates for 10 years from your purchase date. Updates are bug fixes and improvements we make available for your plan.</li><li>Technical support for 3 months from your purchase date, by phone, WhatsApp or email in business hours.',
     '<li>Software updates: bug fixes and improvements we make available for your plan.</li><li>WhatsApp support for 6 months from your purchase date, in business hours.'),
    ('<p>The mobile app needs a server connection and has an additional charge of INR 500 per month on the Growth plan or INR 800 per month on the Pro plan, billed in advance. If it is not paid, we may suspend mobile access. The desktop Software keeps working.',
     '<p>Mobile apps need a server connection. Plans that include mobile use have a server charge, shown on the product page (for example INR 499 to INR 1,999 per month), billed in advance. For Poultry Retailer Flow and Poultry Farmer Flow it is billed yearly at 10 times the monthly charge. If it is not paid, we may suspend sync and mobile access. Data already on your device stays there, and the desktop Software keeps working.'),
    ('<li>Desktop data is stored on your own computer.', '<li>Desktop data is stored on your own computer, and app data on your phone.'),
]


def git_main(path):
    return subprocess.run(['git', 'show', f'main:{path}'], cwd=ROOT, capture_output=True,
                          encoding='utf-8', check=True).stdout


def fix_head(html, extra):
    html = re.sub(r'<link[^>]*Baloo\+2[^>]*>', '', html)
    html = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com">(?=\s*\n)', '', html)
    html = re.sub(r'<link rel="stylesheet" href="/assets/forms\.css[^"]*">\n?', '', html)
    html = re.sub(r'<link rel="stylesheet" href="/assets/(legal|listform)\.css[^"]*">\n?', '', html)
    html = re.sub(r'<style>\.legal.*?</style>\n?', '', html, flags=re.S)
    return html.replace('<!--/pt:head-->', '<!--/pt:head-->\n' + extra, 1)


def set_body(html, body):
    a = html.index('<!--/pt:header-->') + len('<!--/pt:header-->')
    b = html.index('<!--pt:footer-->')
    return html[:a] + '\n' + body + '\n' + html[b:]


def legal(slug, key):
    src = git_main(f'public/{slug}/index.html')
    main = re.search(r'<main[^>]*>(.*?)</main>', src, re.S).group(1)
    if slug == 'software-terms':
        for a, b in SW_FIX:
            assert a in main, (slug, a[:60])
            main = main.replace(a, b)
    h1 = re.search(r'<h1>(.*?)</h1>', main).group(1)
    upd = re.search(r'<p class="upd">Last updated: (.*?)</p>', main).group(1)
    rest = main[re.search(r'<p class="upd">.*?</p>', main).end():]
    intro = re.match(r'\s*<p>(.*?)</p>', rest)
    rest = rest[intro.end():]
    rest = rest.replace('<p><div class="box">', '<div class="box">').replace('</div></p>', '</div>')
    toc = []

    def h2(m):
        n = len(toc) + 1
        title = m.group(1)
        toc.append(f'<li><a href="#s{n}">{re.sub(r"^[0-9]+[.] ", "", title)}</a></li>')
        return f'<h2 id="s{n}">{title}</h2>'
    rest = re.sub(r'<h2>(.*?)</h2>', h2, rest)
    links = ''.join(f'<a href="/{s}/"{" aria-current=page" if s == slug else ""} data-t="{k}_h1">{t}</a>'
                    for s, k, t in (('privacy', 'lg_privacy', 'Privacy Policy'), ('terms', 'lg_terms', 'Terms of Use'),
                                    ('software-terms', 'lg_swterms', 'Software terms'), ('grievance', 'lg_griev', 'Grievance')))
    body = f'''<main id="main">
<section class="lg-top"><div class="lg-wrap">
<nav class="lg-tabs" aria-label="Legal">{links}</nav>
<h1 data-t="{key}_h1">{h1}</h1>
<p class="lg-intro" data-t="{key}_intro">{intro.group(1)}</p>
<p class="lg-upd"><span data-t="{UPD}">Last updated</span>: {upd}</p>
</div></section>
<div class="lg-wrap lg-body">
<aside class="lg-toc"><details open><summary data-t="lg_toc">On this page</summary><ol>{''.join(toc)}</ol></details></aside>
<script>if(matchMedia('(max-width:900px)').matches)document.querySelector('.lg-toc details').open=false</script>
<article class="lg-doc">{rest.strip()}</article>
</div>
</main>'''
    p = ROOT / 'public' / slug / 'index.html'
    html = p.read_text(encoding='utf-8')
    html = fix_head(html, f'<link rel="stylesheet" href="/assets/legal.css?v={LEGAL_V}">')
    html = set_body(html, body)
    p.write_text(html, encoding='utf-8', newline='\n')


WA = '/support?text=' + 'Hi%2C%20mujhe%20PoultryTrading%20ke%20baare%20mein%20poochna%20hai'

CONTACT = f'''<main id="main">
<section class="f-top"><div class="f-wrap">
<h1 data-t="ct_h1">Contact us</h1>
<p data-t="ct_intro">Questions about a listing, an enquiry or our software? WhatsApp is fastest. Or send a message and we reply by email.</p>
</div></section>
<div class="f-wrap"><div class="f-body">
<form id="mainForm" data-form="contact" novalidate>
<div class="grid">
<div class="f"><label for="name"><span data-t="e_name">Your name</span> <span class="req">*</span></label><input id="name" name="name" type="text" maxlength="300" autocomplete="name" required></div>
<div class="f"><label for="email"><span data-t="lf_email">Email</span> <span class="req">*</span></label><input id="email" name="email" type="email" maxlength="300" autocomplete="email" required></div>
<div class="f full"><label for="message"><span data-t="ct_msg">Message</span> <span class="req">*</span></label><textarea id="message" name="message" rows="5" maxlength="2000" placeholder="How can we help?" data-t-ph="ct_msg_ph" required></textarea></div>
</div>
<div class="hp" aria-hidden="true"><label>Leave this empty<input type="text" name="hp" tabindex="-1" autocomplete="off"></label></div>
<div class="cf-turnstile" data-sitekey="0x4AAAAAAGMNWFh2d557FcWL"></div>
<button type="submit" class="btn" id="submitBtn" data-t="ct_send">Send message</button>
<div id="msg" class="msg" role="status" aria-live="polite"></div>
<p class="note" data-t="ct_note">Your email is never shown publicly.</p>
</form>
<div id="success" class="success" hidden><h2 data-t="lf_ok_h">Thank you!</h2><p data-t="ct_ok_p">We have your message and will reply by email.</p><a class="btn" href="/directory/" data-t="ct_ok_btn">Browse the directory</a></div>
<aside class="why">
<h2 data-t="ct_wa_h">Fastest: WhatsApp</h2>
<ul>
<li><strong data-t="ct_wa1">Software, trial or plans</strong><span data-t="ct_wa1d">We reply on WhatsApp, usually the same day.</span></li>
<li><strong data-t="ct_wa2">Listing help</strong><span data-t="ct_wa2d">Add, change or remove your business.</span></li>
<li><strong data-t="ct_wa3">Complaint or removal</strong><span data-t="ct_wa3d">Use the grievance page. We reply within 24 hours.</span></li>
</ul>
<a href="{WA}" class="ct-wa" data-t="ct_wa_btn">WhatsApp us</a>
<a href="mailto:poultrytradingai@gmail.com">poultrytradingai@gmail.com</a>
<a href="/grievance/" data-t="ct_griev">Grievance page</a>
</aside>
</div></div>
</main>'''


def contact():
    p = ROOT / 'public' / 'contact' / 'index.html'
    html = p.read_text(encoding='utf-8')
    html = fix_head(html, '<link rel="stylesheet" href="/assets/listform.css?v=3">')
    html = re.sub(r'<script src="/assets/forms\.js[^"]*"></script>', '<script src="/assets/forms.js?v=3"></script>', html)
    html = set_body(html, CONTACT)
    p.write_text(html, encoding='utf-8', newline='\n')


S = {
 'lg_upd': ('Last updated', 'Last updated', 'अंतिम अपडेट'),
 'lg_toc': ('Is page pe', 'On this page', 'इस पेज पर'),
 'lg_privacy_h1': ('Privacy Policy', 'Privacy Policy', 'गोपनीयता नीति'),
 'lg_privacy_intro': ('Hum kya data lete hain, kyun lete hain, kaun dekh sakta hai, aur aapke paas kya choice hai.',
                      'What personal data we collect through poultrytrading.com, why we collect it, who can see it, and the choices you have.',
                      'हम कौन-सा डेटा लेते हैं, क्यों लेते हैं, कौन देख सकता है, और आपके पास क्या विकल्प हैं।'),
 'lg_terms_h1': ('Terms of Use', 'Terms of Use', 'उपयोग की शर्तें'),
 'lg_terms_intro': ('Site use karne, business list karne, enquiry post karne ya contact dekhne ki shartein.',
                    'These terms apply when you use poultrytrading.com, list a business, post an enquiry, or unlock contact details.',
                    'साइट इस्तेमाल करने, बिज़नेस लिस्ट करने, पूछताछ पोस्ट करने या संपर्क देखने की शर्तें।'),
 'lg_swterms_h1': ('Software terms', 'Software terms', 'सॉफ़्टवेयर शर्तें'),
 'lg_swterms_intro': ('Licence, trial, payment, updates, support aur data — Trader, Retailer aur Farmer Flow ke liye.',
                      'Your licence, trial, payment, updates, support and data for Poultry Trader Flow, Retailer Flow and Farmer Flow.',
                      'लाइसेंस, ट्रायल, पेमेंट, अपडेट, सपोर्ट और डेटा — ट्रेडर, रिटेलर और फ़ार्मर फ़्लो के लिए।'),
 'lg_griev_h1': ('Grievance', 'Grievance', 'शिकायत'),
 'lg_griev_intro': ('Koi content report karna hai, apni details hatwani hain, ya shikayat karni hai? Yahan se.',
                    'Use this page to report content, request removal, exercise your privacy rights, or raise a complaint.',
                    'कोई कंटेंट रिपोर्ट करना है, अपनी जानकारी हटवानी है, या शिकायत करनी है? यहाँ से।'),
 'ct_h1': ('Humse baat karo', 'Contact us', 'हमसे संपर्क करें'),
 'ct_intro': ('Listing, enquiry ya software ke baare mein sawal? WhatsApp sabse fast hai. Ya message bhejo, hum email pe jawab denge.',
              'Questions about a listing, an enquiry or our software? WhatsApp is fastest. Or send a message and we reply by email.',
              'लिस्टिंग, पूछताछ या सॉफ़्टवेयर के बारे में सवाल? WhatsApp सबसे तेज़ है। या मैसेज भेजें, हम ईमेल पर जवाब देंगे।'),
 'ct_msg': ('Message', 'Message', 'संदेश'),
 'ct_msg_ph': ('Kya madad chahiye?', 'How can we help?', 'क्या मदद चाहिए?'),
 'ct_send': ('Message bhejo', 'Send message', 'संदेश भेजें'),
 'ct_note': ('Aapka email kabhi public nahi hota.', 'Your email is never shown publicly.', 'आपका ईमेल कभी सार्वजनिक नहीं होता।'),
 'ct_ok_p': ('Aapka message mil gaya. Hum email pe jawab denge.', 'We have your message and will reply by email.',
             'आपका संदेश मिल गया। हम ईमेल पर जवाब देंगे।'),
 'ct_ok_btn': ('Directory dekho', 'Browse the directory', 'डायरेक्टरी देखें'),
 'ct_wa_h': ('Sabse fast: WhatsApp', 'Fastest: WhatsApp', 'सबसे तेज़: WhatsApp'),
 'ct_wa1': ('Software, trial ya plan', 'Software, trial or plans', 'सॉफ़्टवेयर, ट्रायल या प्लान'),
 'ct_wa1d': ('WhatsApp pe jawab, aksar usi din.', 'We reply on WhatsApp, usually the same day.', 'WhatsApp पर जवाब, अक्सर उसी दिन।'),
 'ct_wa2': ('Listing mein madad', 'Listing help', 'लिस्टिंग में मदद'),
 'ct_wa2d': ('Business add, badlo ya hatao.', 'Add, change or remove your business.', 'बिज़नेस जोड़ें, बदलें या हटाएँ।'),
 'ct_wa3': ('Shikayat ya hatwana', 'Complaint or removal', 'शिकायत या हटवाना'),
 'ct_wa3d': ('Grievance page use karo. 24 ghante mein jawab.', 'Use the grievance page. We reply within 24 hours.',
             'शिकायत पेज इस्तेमाल करें। 24 घंटे में जवाब।'),
 'ct_wa_btn': ('WhatsApp karo', 'WhatsApp us', 'WhatsApp करें'),
 'ct_griev': ('Grievance page', 'Grievance page', 'शिकायत पेज'),
}


def i18n():
    for i, lang in enumerate(('hinglish', 'en', 'hi')):
        p = ROOT / 'public' / 'assets' / 'i18n' / f'{lang}.json'
        d = json.loads(p.read_text(encoding='utf-8'))
        d.update({k: v[i] for k, v in S.items()})
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')


if __name__ == '__main__':
    for slug, key in PAGES.items():
        legal(slug, key)
    contact()
    i18n()
    print('P6: 5 pages,', len(S), 'strings')
