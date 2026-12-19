"""Generate the software pages (option G) and their strings.

Writes public/software/index.html and the three product pages, then merges every string
into public/assets/i18n/{hinglish,en,hi}.json (other languages fall back to English until P7).
Afterwards run tools/apply_partials.py to stamp the shared head/header/footer.

Run from the repo root:  python -X utf8 tools/gen_software.py && python -X utf8 tools/apply_partials.py
Each piece of copy is (Hinglish, English, Hindi). Prices live in PLANS below.
"""
import html
import json
import pathlib
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
STR = {}  # key -> (hinglish, en, hi)
GTM = 'GTM-5F4P8CHG'
SITE = 'https://poultrytrading.com'
CSS_V = 5


def t(key, tri, tag='span', attrs=''):
    """Register a string and return an element that carries it (English in the static HTML)."""
    STR[key] = tri
    a = f' {attrs}' if attrs else ''
    return f'<{tag}{a} data-t="{key}">{html.escape(tri[1], quote=False)}</{tag}>'


def reg(key, tri):
    STR[key] = tri
    return html.escape(tri[1])


def wa(text):
    return '/support?text=' + urllib.parse.quote(text)


WA_ICON = ('<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
           'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>'
           '<path d="M9 9.5c.3 2.6 2.3 4.6 5 5l1.2-1.3-1.8-1-1 .9c-.9-.4-1.6-1.1-2-2l.9-1-1-1.8z"/></svg>')
TICK = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#13703a" stroke-width="2.6" stroke-linecap="round" '
        'aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>')
PAD = ('<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" '
       'stroke-linejoin="round" aria-hidden="true"><rect x="2" y="7" width="20" height="11" rx="4"/><path d="M7 11v3M5.5 12.5h3M15 12h.01M18 13.5h.01"/></svg>')

# ---------- shared strings ----------
SUP = ('6 mahine WhatsApp support', '6 months WhatsApp support', '6 महीने WhatsApp सपोर्ट')
TRIAL30 = ('30 din free trial', '30-day free trial', '30 दिन फ़्री ट्रायल')
ONCE = ('ek baar', 'one-time', 'एक बार')
NO_MONTHLY = ('Koi monthly fee nahi', 'No monthly fee', 'कोई मंथली फ़ीस नहीं')
LIFETIME = ('Lifetime license', 'Lifetime licence', 'लाइफ़टाइम लाइसेंस')
POPULAR = ('SABSE POPULAR', 'MOST POPULAR', 'सबसे लोकप्रिय')
PER_MONTH = ('/mahina', '/month', '/महीना')

PRODUCTS = {
 'trader': dict(
  slug='poultry-trader-flow', name='Poultry Trader Flow', short='Trader Flow', kind='desktop',
  title='Poultry Trader Flow: Billing, Lorry and Ledger Software for Poultry Traders | PoultryTrading',
  desc='Software for wholesale poultry traders: billing on WhatsApp, lorry loads, shrinkage, party ledger and reports. Windows desktop and Android. From ₹12,999. 15-day free trial.',
  status=('Live — abhi available', 'Live — available now', 'लाइव — अभी उपलब्ध'),
  sub=('Wholesale broiler trader ke liye — bill, lorry, shrinkage aur poora hisab ek jagah. Desktop bina internet chalta hai.',
       'For wholesale broiler traders — billing, lorries, shrinkage and all your accounts in one place. The desktop works without internet.',
       'होलसेल ब्रॉयलर ट्रेडर के लिए — बिल, लॉरी, श्रिंकेज और पूरा हिसाब एक जगह। डेस्कटॉप बिना इंटरनेट चलता है।'),
  cta1=('15 din free trial — WhatsApp karo', '15-day free trial — WhatsApp us', '15 दिन फ़्री ट्रायल — WhatsApp करें'),
  cta1_wa='Hi, I want the 15-day free trial of Poultry Trader Flow.',
  trial=('15 din free trial. Pasand aaye tabhi plan lo.', '15-day free trial. Buy a plan only if you like it.', '15 दिन फ़्री ट्रायल। पसंद आए तभी प्लान लें।'),
  hero='/assets/screens/ptf/t1-dash.webp', hero_wh=(1200, 704),
  video='iikeJ0Dee1c',
  zig=[(('Bill banao, WhatsApp pe bhejo', 'Make bills, send them on WhatsApp', 'बिल बनाएँ, WhatsApp पर भेजें'),
        ('Customer ka bill 1 minute mein ready. Ek saath 10 parties ko WhatsApp pe bhejo — koi extra charge nahi.', 'A customer bill is ready in a minute. Send to up to 10 parties at once on WhatsApp — no extra charge.', 'ग्राहक का बिल 1 मिनट में तैयार। एक साथ 10 पार्टियों को WhatsApp पर भेजें — कोई अतिरिक्त चार्ज नहीं।'),
        '/assets/screens/trader-billing-whatsapp.webp'),
       (('Shrinkage pakdo', 'Catch shrinkage', 'श्रिंकेज पकड़ें'),
        ('Har lorry ka shrinkage apne aap — limit se upar wali lorry laal mein.', 'Shrinkage for every lorry, worked out for you — lorries over the limit show in red.', 'हर लॉरी का श्रिंकेज अपने आप — लिमिट से ऊपर वाली लॉरी लाल में।'),
        '/assets/screens/ptf/t4-s1.webp'),
       (('Party ka poora khata', "Every party's full ledger", 'पार्टी का पूरा खाता'),
        ('Kaun kitna dena hai — party statement ek click mein, seedha WhatsApp pe.', 'Who owes how much — a party statement in one click, straight to WhatsApp.', 'कौन कितना देगा — पार्टी स्टेटमेंट एक क्लिक में, सीधे WhatsApp पर।'),
        '/assets/screens/trader-party-statement.webp'),
       (('Business summary', 'Business summary', 'बिज़नेस समरी'),
        ('Outstanding, sale, collection, kharcha — aaj, hafta, mahina, ek page mein.', 'Outstanding, sales, collections, expenses — today, this week, this month, on one page.', 'बकाया, बिक्री, वसूली, ख़र्च — आज, हफ़्ता, महीना, एक पेज में।'),
        '/assets/screens/ptf/t4-r1.webp')],
  cards=[(('Lorry ke papers', 'Lorry papers', 'लॉरी के काग़ज़'), ('Fitness, insurance, PUC — expiry se pehle yaad dilata hai.', 'Fitness, insurance, PUC — reminds you before they expire.', 'फ़िटनेस, इंश्योरेंस, PUC — एक्सपायरी से पहले याद दिलाता है।')),
         (('Farmer payment', 'Farmer payments', 'किसान पेमेंट'), ('Farmer aur seller ko kitna diya, kitna baaki — sab record.', 'What you paid farmers and sellers, and what is due — all recorded.', 'किसान और विक्रेता को कितना दिया, कितना बाक़ी — सब रिकॉर्ड।')),
         (('Data safe', 'Your data stays safe', 'डेटा सुरक्षित'), ('Sab kuch aapke computer mein. Pen drive backup ek click mein.', 'Everything stays on your computer. Pen-drive backup in one click.', 'सब कुछ आपके कंप्यूटर में। पेन ड्राइव बैकअप एक क्लिक में।'))],
  gallery=[('/assets/screens/trader-dashboard.webp', ('Dashboard', 'Dashboard', 'डैशबोर्ड')),
           ('/assets/screens/trader-loads.webp', ('Loads — sale, kharidi, profit', 'Loads — sale, purchase, profit', 'लोड — बिक्री, ख़रीद, मुनाफ़ा')),
           ('/assets/screens/ptf/t2-le1.webp', ('Load entry', 'Load entry', 'लोड एंट्री')),
           ('/assets/screens/trader-weekly-balance-report.webp', ('Weekly balance report', 'Weekly balance report', 'साप्ताहिक बैलेंस रिपोर्ट')),
           ('/assets/screens/ptf/t2-pm.webp', ('Party master', 'Party master', 'पार्टी मास्टर')),
           ('/assets/screens/ptf/t3-ex1.webp', ('Kharcha report', 'Expense report', 'ख़र्च रिपोर्ट')),
           ('/assets/screens/trader-lorry-master.webp', ('Lorry master', 'Lorry master', 'लॉरी मास्टर'))],
  game=('Asli software jaisa game — bill, load, collection khud karke dekho.', 'A game that works like the real software — try billing, loads and collections yourself.', 'असली सॉफ़्टवेयर जैसा गेम — बिल, लोड, वसूली ख़ुद करके देखें।'),
  plans_sub=('Desktop ka ek baar license. Mobile wale plans mein monthly sync charge.', 'One-time licence for the desktop. Plans with phones have a monthly sync charge.', 'डेस्कटॉप का एक बार लाइसेंस। मोबाइल वाले प्लान में मंथली सिंक चार्ज।'),
  plans=[dict(id='desk', name=('Desktop Only', 'Desktop Only', 'Desktop Only'), dev=('1 Windows desktop', '1 Windows desktop', '1 Windows डेस्कटॉप'), price='12,999', mrp='14,999', monthly=None,
              feat=[('Windows desktop software', 'Windows desktop software', 'Windows डेस्कटॉप सॉफ़्टवेयर'), ('Bill, lorry, shrinkage, udhaar, reports', 'Billing, lorries, shrinkage, credit, reports', 'बिल, लॉरी, श्रिंकेज, उधार, रिपोर्ट'), SUP, ('YouTube training videos', 'YouTube training videos', 'YouTube ट्रेनिंग वीडियो')]),
         dict(id='mob', name=('Mobile Only', 'Mobile Only', 'Mobile Only'), dev=('1 Android phone', '1 Android phone', '1 Android फ़ोन'), price='12,999', mrp='14,999', monthly='499', mnote=('Mobile sync aur backup', 'Mobile sync and backup', 'मोबाइल सिंक और बैकअप'),
              feat=[('Android mobile app', 'Android mobile app', 'Android मोबाइल ऐप'), ('Bill, lorry, shrinkage, udhaar, reports', 'Billing, lorries, shrinkage, credit, reports', 'बिल, लॉरी, श्रिंकेज, उधार, रिपोर्ट'), SUP, ('YouTube training videos', 'YouTube training videos', 'YouTube ट्रेनिंग वीडियो')]),
         dict(id='growth', pop=True, name=('Growth · Mobile Reports', 'Growth · Mobile Reports', 'Growth · Mobile Reports'), dev=('1 desktop + 5 mobiles', '1 desktop + 5 phones', '1 डेस्कटॉप + 5 मोबाइल'), price='21,999', mrp='24,999', monthly='899', mnote=('Mobile sync — data connectivity ke liye', 'Mobile sync — keeps phones connected to your data', 'मोबाइल सिंक — डेटा कनेक्टिविटी के लिए'),
              feat=[('Windows desktop software', 'Windows desktop software', 'Windows डेस्कटॉप सॉफ़्टवेयर'), ('Mobile app — reports dekhne ke liye', 'Mobile app — view reports', 'मोबाइल ऐप — रिपोर्ट देखने के लिए'), SUP, ('YouTube training videos', 'YouTube training videos', 'YouTube ट्रेनिंग वीडियो')]),
         dict(id='full', name=('Full Control', 'Full Control', 'Full Control'), dev=('1 desktop + 10 mobiles', '1 desktop + 10 phones', '1 डेस्कटॉप + 10 मोबाइल'), price='36,999', mrp='49,999', monthly='1,999', mnote=('Full Control sync — data connectivity ke liye', 'Full Control sync — keeps phones connected to your data', 'फ़ुल कंट्रोल सिंक — डेटा कनेक्टिविटी के लिए'),
              feat=[('Windows desktop software', 'Windows desktop software', 'Windows डेस्कटॉप सॉफ़्टवेयर'), ('Poora mobile app — data entry', 'Full mobile app — data entry', 'पूरा मोबाइल ऐप — डेटा एंट्री'), ('Field team, delivery aur collection', 'Field team, delivery and collection', 'फ़ील्ड टीम, डिलीवरी और वसूली'), SUP])],
  plans_note=('Network version (kai desktop) ke liye WhatsApp karo.', 'Need several desktops (network version)? WhatsApp us.', 'नेटवर्क वर्ज़न (कई डेस्कटॉप) के लिए WhatsApp करें।'),
  plan_cta=('WhatsApp pe lo', 'Get it on WhatsApp', 'WhatsApp पर लें'),
  steps=[(('WhatsApp karo', 'WhatsApp us', 'WhatsApp करें'), ('“Trader Flow chahiye” likh ke bhejo.', 'Send “I want Trader Flow”.', '“Trader Flow चाहिए” लिखकर भेजें।')),
         (('Setup file lo', 'Get the setup file', 'सेटअप फ़ाइल लें'), ('Hum WhatsApp pe setup file bhejenge. 15 din free chalao.', 'We send the setup file on WhatsApp. Use it free for 15 days.', 'हम WhatsApp पर सेटअप फ़ाइल भेजेंगे। 15 दिन फ़्री चलाएँ।')),
         (('Install karo', 'Install', 'इंस्टॉल करें'), ('Double click — ho gaya. Madad ke liye YouTube video.', 'Double-click and you are done. A YouTube video helps.', 'डबल क्लिक — हो गया। मदद के लिए YouTube वीडियो।')),
         (('Plan lo', 'Pick a plan', 'प्लान लें'), ('Pasand aaye toh UPI se payment. Data wahi rahega.', 'Like it? Pay by UPI. Your data stays.', 'पसंद आए तो UPI से पेमेंट। डेटा वही रहेगा।'))],
  faq=[(('Kya internet chahiye?', 'Do I need internet?', 'क्या इंटरनेट चाहिए?'), ('Desktop Only pe nahi — bijli hai toh kaam hai. Mobile wale plans mein phone sync ke liye internet chahiye.', 'Not on Desktop Only — it works offline. Plans with phones need internet to sync the phones.', 'Desktop Only पर नहीं — बिजली है तो काम है। मोबाइल वाले प्लान में फ़ोन सिंक के लिए इंटरनेट चाहिए।')),
       (('Ek baar payment ke baad koi charge?', 'Any charge after the one-time payment?', 'एक बार पेमेंट के बाद कोई चार्ज?'), ('Desktop Only pe koi monthly fee nahi. Mobile Only, Growth aur Full Control mein monthly sync charge hai.', 'Desktop Only has no monthly fee. Mobile Only, Growth and Full Control have a monthly sync charge.', 'Desktop Only पर कोई मंथली फ़ीस नहीं। Mobile Only, Growth और Full Control में मंथली सिंक चार्ज है।')),
       (('Computer nahi aata — use kar sakta hoon?', "I'm not good with computers — can I use it?", 'कंप्यूटर नहीं आता — इस्तेमाल कर सकता हूँ?'), ('Haan. Jo WhatsApp chalata hai woh yeh bhi chala sakta hai. Step-by-step video aur practice game bhi hai.', 'Yes. If you can use WhatsApp, you can use this. There are step-by-step videos and a practice game too.', 'हाँ। जो WhatsApp चलाता है वह यह भी चला सकता है। स्टेप-बाय-स्टेप वीडियो और प्रैक्टिस गेम भी है।')),
       (('Problem aaye toh?', 'What if I get stuck?', 'समस्या आए तो?'), ('Seedha WhatsApp karo — 6 mahine personal support. Koi IVR nahi.', 'WhatsApp us directly — 6 months of personal support. No phone menus.', 'सीधे WhatsApp करें — 6 महीने पर्सनल सपोर्ट। कोई IVR नहीं।'))],
  cta_title=('Ready ho? WhatsApp karo — install tak poori madad.', 'Ready? WhatsApp us — we help you all the way to install.', 'तैयार हैं? WhatsApp करें — इंस्टॉल तक पूरी मदद।'),
  cta_btn=('WhatsApp karo', 'WhatsApp us', 'WhatsApp करें'),
 ),
 'retailer': dict(
  slug='poultry-retailer-flow', name='Poultry Retailer Flow', short='Retailer Flow', kind='phone',
  title='Poultry Retailer Flow: Chicken Shop Billing, Credit and Stock App | PoultryTrading',
  desc='Android app for retail chicken shops: daily sales bills, customer credit, cutting stock and reports. Works offline. 30-day free trial, no payment. From ₹14,999.',
  status=('Live — 30 din free trial', 'Live — 30-day free trial', 'लाइव — 30 दिन फ़्री ट्रायल'),
  sub=('Chicken dukaan ke liye — roz ki bikri, kaati, stock aur customer khata. Android app, offline chalta hai.',
       'For retail chicken shops — daily sales, cutting, stock and customer credit. Android app that works offline.',
       'चिकन दुकान के लिए — रोज़ की बिक्री, कटाई, स्टॉक और ग्राहक खाता। Android ऐप, ऑफ़लाइन चलता है।'),
  cta1=('30 din free try karo', 'Try free for 30 days', '30 दिन फ़्री आज़माएँ'),
  cta1_wa='Hi, I want to start the 30-day free trial of Poultry Retailer Flow.',
  trial=('30 din free — koi payment nahi.', '30 days free — no payment.', '30 दिन फ़्री — कोई पेमेंट नहीं।'),
  hero='/assets/screens/prf/s_bikri_01.webp', hero_wh=(400, 896),
  zig=[(('Bikri bill', 'Sales bill', 'बिक्री बिल'), ('Walk-in, khata ya hotel — kg ya nag, rate apne aap. Bill 1 minute mein.', 'Walk-in, credit or hotel — by kg or by piece, the rate fills itself. A bill in a minute.', 'वॉक-इन, खाता या होटल — किलो या नग, रेट अपने आप। बिल 1 मिनट में।'), '/assets/screens/prf/s_bikri_09.webp'),
       (('Customer khata', 'Customer credit', 'ग्राहक खाता'), ('Kaun kitna dena hai — hara lena, laal dena.', 'Who owes you and whom you owe — green to collect, red to pay.', 'कौन कितना देगा — हरा लेना, लाल देना।'), '/assets/screens/prf/o_khata_02.webp'),
       (('Kaati', 'Cutting', 'कटाई'), ('Zinda se gosht — kitna kata, yield kitna, apne aap.', 'Live bird to meat — how much was cut and the yield, worked out for you.', 'ज़िंदा से गोश्त — कितना कटा, यील्ड कितना, अपने आप।'), '/assets/screens/prf/s_kaati_03.webp'),
       (('Report', 'Reports', 'रिपोर्ट'), ('Kharidi, kaati yield, udhaar, cash short — aaj se mahine tak.', 'Purchases, cutting yield, credit, cash short — from today to the whole month.', 'ख़रीद, कटाई यील्ड, उधार, कैश शॉर्ट — आज से महीने तक।'), '/assets/screens/prf/o_reports_03.webp')],
  cards=[(('Staff phones', 'Staff phones', 'स्टाफ़ फ़ोन'), ('Counter, kaati, delivery — sab phones sync mein. Staff sirf apna kaam dekhe.', 'Counter, cutting, delivery — all phones in sync. Staff see only their own work.', 'काउंटर, कटाई, डिलीवरी — सब फ़ोन सिंक में। स्टाफ़ सिर्फ़ अपना काम देखे।')),
         (('Backup', 'Backup', 'बैकअप'), ('Online backup — phone kho jaye toh bhi data safe.', 'Online backup — your data is safe even if the phone is lost.', 'ऑनलाइन बैकअप — फ़ोन खो जाए तो भी डेटा सुरक्षित।')),
         (('Aaj ka rate', "Today's rate", 'आज का रेट'), ('Sab dukaano ka rate ek jagah se set karo.', 'Set the rate for all your shops from one place.', 'सब दुकानों का रेट एक जगह से सेट करें।'))],
  gallery=[('/assets/screens/prf/o_rate_02.webp', ('Aaj ka rate — sab shops', "Today's rate — all shops", 'आज का रेट — सब दुकानें')),
           ('/assets/screens/prf/s_hisaab_03.webp', ('Din ka hisaab', "The day's accounts", 'दिन का हिसाब')),
           ('/assets/screens/prf/s_kharidi_05.webp', ('Kharidi entry', 'Purchase entry', 'ख़रीद एंट्री')),
           ('/assets/screens/prf/s_udhaar_03.webp', ('Khata bikri', 'Sale on credit', 'खाता बिक्री')),
           ('/assets/screens/prf/s_bikri_06.webp', ('Nag aur kg', 'By piece and by kg', 'नग और किलो')),
           ('/assets/screens/prf/o_staff_02.webp', ('Staff aur settings', 'Staff and settings', 'स्टाफ़ और सेटिंग्स'))],
  game=('Asli app jaisa game — bikri, kaati, khata khud karke dekho.', 'A game that works like the real app — try sales, cutting and credit yourself.', 'असली ऐप जैसा गेम — बिक्री, कटाई, खाता ख़ुद करके देखें।'),
  extra=('Bikri, kaati, stock, khata', 'Sales, cutting, stock, credit', 'बिक्री, कटाई, स्टॉक, खाता'),
  steps=[(('App lo', 'Get the app', 'ऐप लें'), ('Download link WhatsApp pe milega.', 'We send the download link on WhatsApp.', 'डाउनलोड लिंक WhatsApp पर मिलेगा।')),
         (('Dukaan ki details bharo', 'Add your shop', 'दुकान की जानकारी भरें'), ('Naam, WhatsApp, pata — 30 din free shuru.', 'Name, WhatsApp, address — your 30 free days start.', 'नाम, WhatsApp, पता — 30 दिन फ़्री शुरू।')),
         (('Kaam shuru', 'Start working', 'काम शुरू'), ('Bikri, khata, stock — pehle din se.', 'Sales, credit, stock — from day one.', 'बिक्री, खाता, स्टॉक — पहले दिन से।')),
         (('Pasand aaye toh plan lo', 'Like it? Pick a plan', 'पसंद आए तो प्लान लें'), ('Trial ke baad plan chuno. Data wahi rahega.', 'Choose a plan after the trial. Your data stays.', 'ट्रायल के बाद प्लान चुनें। डेटा वही रहेगा।'))],
  faq_extra=(('Server charge kyun?', 'Why a server charge?', 'सर्वर चार्ज क्यों?'), ('Online backup aur phones ke beech sync ke liye. Saal mein ek baar — 2 mahine free.', 'For online backup and syncing between phones. Billed once a year — 2 months free.', 'ऑनलाइन बैकअप और फ़ोनों के बीच सिंक के लिए। साल में एक बार — 2 महीने फ़्री।')),
 ),
 'farmer': dict(
  slug='poultry-farmer-flow', name='Poultry Farmer Flow', short='Farmer Flow', kind='phone', langs='hi,en,mr',
  title='Poultry Farmer Flow: Broiler Farm Management App | PoultryTrading',
  desc='Android app for broiler farms: daily entry, feed stock, medicine and vaccine plan, batch accounts and FCR. Works offline, in 4 languages. 30-day free trial, no payment. From ₹14,999.',
  status=('Live — 30 din free trial', 'Live — 30-day free trial', 'लाइव — 30 दिन फ़्री ट्रायल'),
  sub=('Broiler farm ke liye — daily entry, daana stock, vaccine plan aur batch ka poora hisaab. Android app, offline chalta hai.',
       'For broiler farms — daily entries, feed stock, vaccine plan and full batch accounts. Android app that works offline.',
       'ब्रॉयलर फ़ार्म के लिए — रोज़ की एंट्री, दाना स्टॉक, वैक्सीन प्लान और बैच का पूरा हिसाब। Android ऐप, ऑफ़लाइन चलता है।'),
  cta1=('30 din free try karo', 'Try free for 30 days', '30 दिन फ़्री आज़माएँ'),
  cta1_wa='Hi, I want to start the 30-day free trial of Poultry Farmer Flow.',
  trial=('30 din free — koi payment nahi.', '30 days free — no payment.', '30 दिन फ़्री — कोई पेमेंट नहीं।'),
  hero='/assets/screens/pff/hinglish/o_batch_01.webp', hero_wh=(400, 896),
  zig=[(('Daily entry', 'Daily entry', 'रोज़ की एंट्री'), ('Mare, daana bori, wazan — 1 minute mein. Supervisor apne phone se.', 'Deaths, feed bags, weight — in a minute. Supervisors enter from their own phone.', 'मरे, दाना बोरी, वज़न — 1 मिनट में। सुपरवाइज़र अपने फ़ोन से।'), '/assets/screens/pff/hinglish/s_daana_03.webp'),
       (('Dawa aur vaccine', 'Medicine and vaccines', 'दवा और वैक्सीन'), ('Kab kaunsi dawa, kaunsi vaccine — din ke hisaab se plan.', 'Which medicine and vaccine, and when — planned by the day of the batch.', 'कब कौन-सी दवा, कौन-सी वैक्सीन — दिन के हिसाब से प्लान।'), '/assets/screens/pff/hinglish/o_dawa_02.webp'),
       (('Roz ki jaanch', 'Daily checks', 'रोज़ की जाँच'), ('Paani, drinker, parde, light — haan ya nahi mein checklist.', 'Water, drinkers, curtains, light — a yes-or-no checklist.', 'पानी, ड्रिंकर, पर्दे, लाइट — हाँ या ना में चेकलिस्ट।'), '/assets/screens/pff/hinglish/s_jaanch_02.webp'),
       (('Report', 'Reports', 'रिपोर्ट'), ('Aaj, kal, hafta, mahina — shed wise report, FCR ke saath.', 'Today, yesterday, this week, this month — shed-wise reports with FCR.', 'आज, कल, हफ़्ता, महीना — शेड वाइज़ रिपोर्ट, FCR के साथ।'), '/assets/screens/pff/hinglish/o_report_02.webp')],
  cards=[(('Trader se link', 'Link with your trader', 'ट्रेडर से लिंक'), ('Trader ke saath batch share karo — sirf dekhne ke liye.', 'Share a batch with your trader — view only.', 'ट्रेडर के साथ बैच शेयर करें — सिर्फ़ देखने के लिए।')),
         (('4 bhasha', '4 languages', '4 भाषाएँ'), ('Hinglish, मराठी, हिंदी, English.', 'Hinglish, मराठी, हिंदी, English.', 'Hinglish, मराठी, हिंदी, English.')),
         (('Batch hisaab', 'Batch accounts', 'बैच हिसाब'), ('FCR, production cost, growing charge — batch band hote hi.', 'FCR, production cost, growing charge — the moment a batch closes.', 'FCR, प्रोडक्शन कॉस्ट, ग्रोइंग चार्ज — बैच बंद होते ही।'))],
  gallery=[('/assets/screens/pff/hinglish/s_wazan_03.webp', ('Wazan', 'Weight', 'वज़न')),
           ('/assets/screens/pff/hinglish/s_paani_02.webp', ('Paani jaanch', 'Water check', 'पानी जाँच')),
           ('/assets/screens/pff/hinglish/o_batch_02.webp', ('Batch menu', 'Batch menu', 'बैच मेनू')),
           ('/assets/screens/pff/hinglish/s_bikri_03.webp', ('Bikri booking', 'Sale booking', 'बिक्री बुकिंग')),
           ('/assets/screens/pff/hinglish/s_din_02.webp', ('Supervisor ka din', "Supervisor's day", 'सुपरवाइज़र का दिन')),
           ('/assets/screens/pff/hinglish/s_mare_02.webp', ('Mare entry', 'Mortality entry', 'मरे एंट्री'))],
  game=('Asli app jaisa game — daily entry, daana, jaanch khud karke dekho.', 'A game that works like the real app — try daily entries, feed and checks yourself.', 'असली ऐप जैसा गेम — रोज़ की एंट्री, दाना, जाँच ख़ुद करके देखें।'),
  extra=('Daily entry, daana, vaccine, batch hisaab', 'Daily entry, feed, vaccines, batch accounts', 'रोज़ की एंट्री, दाना, वैक्सीन, बैच हिसाब'),
  steps=[(('App lo', 'Get the app', 'ऐप लें'), ('Download link WhatsApp pe milega.', 'We send the download link on WhatsApp.', 'डाउनलोड लिंक WhatsApp पर मिलेगा।')),
         (('Farm ki details bharo', 'Add your farm', 'फ़ार्म की जानकारी भरें'), ('Farm, gaon, WhatsApp — 30 din free shuru.', 'Farm, village, WhatsApp — your 30 free days start.', 'फ़ार्म, गाँव, WhatsApp — 30 दिन फ़्री शुरू।')),
         (('Batch shuru karo', 'Start a batch', 'बैच शुरू करें'), ('Chicks, daana, daily entry — pehle din se.', 'Chicks, feed, daily entries — from day one.', 'चूज़े, दाना, रोज़ की एंट्री — पहले दिन से।')),
         (('Pasand aaye toh plan lo', 'Like it? Pick a plan', 'पसंद आए तो प्लान लें'), ('Trial ke baad plan chuno. Data wahi rahega.', 'Choose a plan after the trial. Your data stays.', 'ट्रायल के बाद प्लान चुनें। डेटा वही रहेगा।'))],
  faq_extra=(('Supervisor bhi use kar sakta hai?', 'Can my supervisor use it too?', 'क्या सुपरवाइज़र भी इस्तेमाल कर सकता है?'), ('Haan — Growth ya Full Control plan mein har phone pe entry, owner sab dekhe.', 'Yes — on Growth or Full Control each phone can enter data, and the owner sees everything.', 'हाँ — Growth या Full Control प्लान में हर फ़ोन पर एंट्री, मालिक सब देखे।')),
 ),
}

# Retailer + Farmer share plans, FAQ and closing copy
YR = lambda y: (f'Server · saal mein ek baar ₹{y} (2 mahine free)', f'Server · billed yearly ₹{y} (2 months free)', f'सर्वर · साल में एक बार ₹{y} (2 महीने फ़्री)')
for k in ('retailer', 'farmer'):
    p = PRODUCTS[k]
    p['plans_sub'] = ('Android app — ek baar license + server charge. Desktop jald aayega.', 'Android app — one-time licence plus a server charge. Desktop coming soon.', 'Android ऐप — एक बार लाइसेंस + सर्वर चार्ज। डेस्कटॉप जल्द आएगा।')
    p['plans'] = [
        dict(id='mob', name=('Mobile Only', 'Mobile Only', 'Mobile Only'), dev=('1 Android phone', '1 Android phone', '1 Android फ़ोन'), price='14,999', mrp='17,999', monthly='499', mnote=YR('4,990'),
             feat=[('Offline chalta hai', 'Works offline', 'ऑफ़लाइन चलता है'), ('Online backup aur sync', 'Online backup and sync', 'ऑनलाइन बैकअप और सिंक'), p['extra'], TRIAL30, SUP]),
        dict(id='team', pop=True, name=('Growth · Team', 'Growth · Team', 'Growth · Team'), dev=('5 Android phones', '5 Android phones', '5 Android फ़ोन'), price='21,999', mrp='24,999', monthly='1,299', mnote=YR('12,990'),
             feat=[('Sab phones sync mein', 'All phones in sync', 'सब फ़ोन सिंक में'), ('Owner sab dekhe, staff sirf apna kaam', 'Owner sees everything, staff only their work', 'मालिक सब देखे, स्टाफ़ सिर्फ़ अपना काम'), p['extra'], TRIAL30, SUP]),
        dict(id='full', name=('Full Control', 'Full Control', 'Full Control'), dev=('10 Android phones', '10 Android phones', '10 Android फ़ोन'), price='29,999', mrp='39,999', monthly='1,899', mnote=YR('18,990'),
             feat=[('Badi team ya kai location', 'Bigger teams or several locations', 'बड़ी टीम या कई लोकेशन'), ('Owner sab dekhe, staff sirf apna kaam', 'Owner sees everything, staff only their work', 'मालिक सब देखे, स्टाफ़ सिर्फ़ अपना काम'), p['extra'], TRIAL30, SUP])]
    p['plans_note'] = ('Desktop + mobile plan — jald aayega. Notify ke liye WhatsApp karo.', 'Desktop + mobile plan — coming soon. WhatsApp us to be told first.', 'डेस्कटॉप + मोबाइल प्लान — जल्द आएगा। सूचना के लिए WhatsApp करें।')
    p['plan_cta'] = ('30 din free try karo', 'Try free for 30 days', '30 दिन फ़्री आज़माएँ')
    p['faq'] = [(('Trial mein payment lagega?', 'Do I pay during the trial?', 'ट्रायल में पेमेंट लगेगा?'), ('Nahi. 30 din free — koi payment nahi.', 'No. 30 days free — no payment.', 'नहीं। 30 दिन फ़्री — कोई पेमेंट नहीं।')),
                (('Trial ke baad kya hoga?', 'What happens after the trial?', 'ट्रायल के बाद क्या होगा?'), ('Plan nahi liya toh 7 din sirf dekh sakte ho, phir app band. Data delete nahi hota.', 'Without a plan you can only view for 7 more days, then the app locks. Your data is not deleted.', 'प्लान नहीं लिया तो 7 दिन सिर्फ़ देख सकते हैं, फिर ऐप बंद। डेटा डिलीट नहीं होता।')),
                p['faq_extra'],
                (('Internet chahiye?', 'Do I need internet?', 'इंटरनेट चाहिए?'), ('Entry offline hoti hai. Sync aur backup ke liye kabhi-kabhi internet chahiye.', 'Entries work offline. Sync and backup need internet now and then.', 'एंट्री ऑफ़लाइन होती है। सिंक और बैकअप के लिए कभी-कभी इंटरनेट चाहिए।'))]
    p['cta_title'] = ('30 din free chalao. Pasand aaye tabhi lo.', 'Use it free for 30 days. Buy only if you like it.', '30 दिन फ़्री चलाएँ। पसंद आए तभी लें।')
    p['cta_btn'] = ('Free trial shuru karo', 'Start the free trial', 'फ़्री ट्रायल शुरू करें')


# ---------- Poultry Processing Flow (desktop; no screenshots yet) ----------
TRIAL15 = ('15 din free trial — pasand aaye tabhi plan lo', '15-day free trial: buy a plan only if you like it', '15 दिन फ़्री ट्रायल — पसंद आए तभी प्लान लें')
PRODUCTS['processing'] = dict(
  slug='poultry-processing-flow', name='Poultry Processing Flow', short='Processing Flow', kind='desktop', os='Windows',
  title='Poultry Processing Flow: Software for Chicken Processing, Cutting and Packing Plants | PoultryTrading',
  desc='Software for poultry processing, cutting and packing plants: batches and yield, cold chain, FSSAI-format labels and registers, GST bills, job work, crates and ledgers. Windows desktop. From ₹24,999. 15-day free trial.',
  og='/assets/logos/poultry-processing-flow.png',
  hero='/assets/screens/ppf/dashboard.webp', hero_wh=(1200, 717),
  gallery=[('/assets/screens/ppf/batch-intake.webp', ('Batch — lifting aur arrival', 'Batch — lifting and arrival', 'बैच — लिफ़्टिंग और अराइवल')),
           ('/assets/screens/ppf/chiller.webp', ('Chiller aur freezer temperature', 'Chiller and freezer temperatures', 'चिलर और फ़्रीज़र तापमान')),
           ('/assets/screens/ppf/packing.webp', ('Packing aur label', 'Packing and labels', 'पैकिंग और लेबल')),
           ('/assets/screens/ppf/tax-invoice.webp', ('GST tax invoice', 'GST tax invoice', 'GST टैक्स इनवॉइस')),
           ('/assets/screens/ppf/fssai.webp', ('FSSAI registers aur reminders', 'FSSAI registers and reminders', 'FSSAI रजिस्टर और रिमाइंडर')),
           ('/assets/screens/ppf/yield.webp', ('Yield aur shrink report', 'Yield and shrink report', 'यील्ड और श्रिंक रिपोर्ट')),
           ('/assets/screens/ppf/cut-share.webp', ('Cut share', 'Cut share', 'कट शेयर')),
           ('/assets/screens/ppf/ledgers.webp', ('Receivables ageing', 'Receivables ageing', 'बकाया एजिंग')),
           ('/assets/screens/ppf/crates.webp', ('Crate hisaab', 'Crate tracking', 'क्रेट हिसाब')),
           ('/assets/screens/ppf/stock.webp', ('Stock batch-wise, use-by ke saath', 'Stock by batch, with use-by', 'स्टॉक बैच-वाइज़, यूज़-बाय के साथ'))],
  status=('FSSAI compliance ke liye bana', 'Built for FSSAI compliance', 'FSSAI अनुपालन के लिए बना'),
  sub=('Zinda birds andar, packed chicken bahar. Har batch, har kg, har bill: yield, cold chain, GST aur FSSAI registers ek jagah.',
       'Live birds in, packed chicken out. Every batch, every kg, every bill: yield, cold chain, GST and FSSAI registers in one place.',
       'ज़िंदा पक्षी अंदर, पैक्ड चिकन बाहर। हर बैच, हर किलो, हर बिल: यील्ड, कोल्ड चेन, GST और FSSAI रजिस्टर एक जगह।'),
  who=('Poultry processing plant, cutting unit aur packaging unit ke liye — apni bikri, clients ke liye job work, ya dono.',
       'For poultry processing plants, cutting units and packaging units that do own sales, job work for clients, or both.',
       'पोल्ट्री प्रोसेसिंग प्लांट, कटिंग यूनिट और पैकेजिंग यूनिट के लिए — अपनी बिक्री, क्लाइंट के लिए जॉब वर्क, या दोनों।'),
  cta1=('15 din free trial shuru karo', 'Start 15-day free trial', '15 दिन फ़्री ट्रायल शुरू करें'),
  cta1_wa='Hi, I want the 15-day free trial of Poultry Processing Flow.',
  cta2=('WhatsApp karo', 'WhatsApp us', 'WhatsApp करें'),
  cta2_wa='Hi, I want to know more about Poultry Processing Flow.',
  trial=('15 din free trial. Pasand aaye tabhi plan lo.', '15-day free trial. Buy a plan only if you like it.', '15 दिन फ़्री ट्रायल। पसंद आए तभी प्लान लें।'),
  feat_h=('Kya kaam aata hai?', 'What it does', 'क्या काम आता है?'),
  cards=[(('Batch aur yield', 'Batches & yield', 'बैच और यील्ड'), ('Birds, zinda wazan, raste mein mare, cut-wise output, CP ke saath aur bina yield %.', 'Birds, live weight, deaths in transit, cut-wise output, yield % with and without CP.', 'पक्षी, ज़िंदा वज़न, रास्ते में मरे, कट-वाइज़ आउटपुट, CP के साथ और बिना यील्ड %।')),
         (('Processing aur cold chain', 'Processing & cold chain', 'प्रोसेसिंग और कोल्ड चेन'), ('Scalding aur chiller log, chiller/freezer temperature register, range se bahar hone pe alert.', 'Scalding and chiller log, chiller/freezer temperature register, out-of-range alerts.', 'स्कैल्डिंग और चिलर लॉग, चिलर/फ़्रीज़र तापमान रजिस्टर, रेंज से बाहर होने पर अलर्ट।')),
         (('Packing aur label', 'Packing & labels', 'पैकिंग और लेबल'), ('Retail aur bulk pack, FSSAI-format label — batch, packed-on aur use-by date ke saath.', 'Retail and bulk packs, FSSAI-format labels with batch, packed-on and use-by dates.', 'रिटेल और बल्क पैक, FSSAI-फ़ॉर्मेट लेबल — बैच, पैक्ड-ऑन और यूज़-बाय तारीख़ के साथ।')),
         (('Stock', 'Stock', 'स्टॉक'), ('Chilled aur frozen stock batch-wise, use-by alert, pehle expiry wala pehle bahar.', 'Chilled and frozen stock by batch, use-by alerts, first-expiry-first-out.', 'चिल्ड और फ़्रोज़न स्टॉक बैच-वाइज़, यूज़-बाय अलर्ट, पहले एक्सपायरी वाला पहले बाहर।')),
         (('Order aur GST bill', 'Orders & GST bills', 'ऑर्डर और GST बिल'), ('Tax invoice, bill of supply, job-work invoice, credit/debit note, IGST/CGST/SGST — WhatsApp pe bhejo.', 'Tax invoice, bill of supply, job-work invoice, credit/debit notes, IGST/CGST/SGST, sent on WhatsApp.', 'टैक्स इनवॉइस, बिल ऑफ़ सप्लाई, जॉब-वर्क इनवॉइस, क्रेडिट/डेबिट नोट, IGST/CGST/SGST — WhatsApp पर भेजें।')),
         (('Job work', 'Job work', 'जॉब वर्क'), ('Charge per bird, per zinda kg ya per output kg; client ke liye kharide birds cost pe ya cost + margin pe bill.', 'Charge per bird, per live kg or per output kg; birds bought for the client billed at cost or cost + margin.', 'चार्ज प्रति पक्षी, प्रति ज़िंदा किलो या प्रति आउटपुट किलो; क्लाइंट के लिए ख़रीदे पक्षी लागत पर या लागत + मार्जिन पर बिल।')),
         (('Payment aur khata', 'Payments & ledgers', 'पेमेंट और खाता'), ('Receivables ageing, party statement, cash book, bank book, day book.', 'Receivables ageing, party statements, cash book, bank book, day book.', 'बकाया एजिंग, पार्टी स्टेटमेंट, कैश बुक, बैंक बुक, डे बुक।')),
         (('Crate', 'Crates', 'क्रेट'), ('Har party ke crate gaye aur wapas aaye; khoye ya toote crate (photo ke saath) debit note se bill.', 'Crates out and returned per party, lost or damaged crates (with photo) billed by debit note.', 'हर पार्टी के क्रेट गए और वापस आए; खोए या टूटे क्रेट (फ़ोटो के साथ) डेबिट नोट से बिल।')),
         (('Gaadi aur trip', 'Vehicles & trips', 'गाड़ी और ट्रिप'), ('Apni aur kiraye ki gaadi, load aur drop pe reefer temperature, per kg trip kharcha, kiraya payment.', 'Own and hired vehicles, reefer temperature at load and drop, trip cost per kg, hire payments.', 'अपनी और किराए की गाड़ी, लोड और ड्रॉप पर रीफ़र तापमान, प्रति किलो ट्रिप ख़र्च, किराया पेमेंट।')),
         (('Kharcha aur labour', 'Expenses & labour', 'ख़र्च और लेबर'), ('Haaziri, overtime, wage sheet, per batch labour kharcha.', 'Attendance, overtime, wage sheet, labour cost per batch.', 'हाज़िरी, ओवरटाइम, वेज शीट, प्रति बैच लेबर ख़र्च।')),
         (('FSSAI registers', 'FSSAI registers', 'FSSAI रजिस्टर'), ('Vet check, safai, pest control, paani test, worker health, training — saath mein one-click audit pack aur batch recall report.', 'Vet checks, cleaning, pest control, water tests, worker health, training, plus a one-click audit pack and a batch recall report.', 'वेट जाँच, सफ़ाई, पेस्ट कंट्रोल, पानी टेस्ट, वर्कर स्वास्थ्य, ट्रेनिंग — साथ में वन-क्लिक ऑडिट पैक और बैच रिकॉल रिपोर्ट।')),
         (('Reports', 'Reports', 'रिपोर्ट'), ('Batch profit, yield aur shrink trend, cut share, GST register; print, PDF ya Excel.', 'Batch profit, yield and shrink trend, cut share, GST register; print, PDF or Excel.', 'बैच मुनाफ़ा, यील्ड और श्रिंक ट्रेंड, कट शेयर, GST रजिस्टर; प्रिंट, PDF या Excel।'))],
  also_h=('Aur bhi', 'Also', 'और भी'),
  also=[('5 bhasha: English, Hinglish, Hindi, Marathi, Urdu', '5 languages: English, Hinglish, Hindi, Marathi, Urdu', '5 भाषाएँ: English, Hinglish, हिंदी, मराठी, उर्दू'),
        ('Roles aur permissions owner tay kare', 'Roles and permissions decided by the owner', 'रोल और परमिशन मालिक तय करे'),
        ('Encrypted data jo aapke computer pe hi rahe', 'Encrypted data that stays on your computer', 'एन्क्रिप्टेड डेटा जो आपके कंप्यूटर पर ही रहे'),
        ('Automatic backup', 'Automatic backups', 'ऑटोमैटिक बैकअप')],
  plans_sub=('Desktop ka ek baar license. Mobile wale plans mein monthly sync charge.', 'One-time licence for the desktop. Plans with phones have a monthly sync charge.', 'डेस्कटॉप का एक बार लाइसेंस। मोबाइल वाले प्लान में मंथली सिंक चार्ज।'),
  plans=[dict(id='desk', name=('Desktop Only', 'Desktop Only', 'Desktop Only'), dev=('1 Windows desktop', '1 Windows desktop', '1 Windows डेस्कटॉप'), price='24,999', mrp='29,999', monthly=None,
              feat=[('Windows desktop software', 'Windows desktop software', 'Windows डेस्कटॉप सॉफ़्टवेयर'), SUP, TRIAL15]),
         dict(id='growth', pop=True, name=('Growth · Owner Reports', 'Growth · Owner Reports', 'Growth · Owner Reports'), dev=('1 desktop + 5 phones', '1 desktop + 5 phones', '1 डेस्कटॉप + 5 फ़ोन'), price='39,999', mrp='49,999', monthly='1,499', mnote=('Mobile sync', 'Mobile sync', 'मोबाइल सिंक'),
              feat=[('Windows desktop software', 'Windows desktop software', 'Windows डेस्कटॉप सॉफ़्टवेयर'), ('Owner app — reports dekhne ke liye', 'Owner app to view reports', 'मालिक ऐप — रिपोर्ट देखने के लिए'), SUP, TRIAL15]),
         dict(id='full', name=('Full Control', 'Full Control', 'Full Control'), dev=('1 desktop + 10 phones', '1 desktop + 10 phones', '1 डेस्कटॉप + 10 फ़ोन'), price='59,999', mrp='79,999', monthly='2,999', mnote=('Full control sync', 'Full control sync', 'फ़ुल कंट्रोल सिंक'),
              feat=[('Windows desktop software', 'Windows desktop software', 'Windows डेस्कटॉप सॉफ़्टवेयर'), ('Poora mobile app — plant, delivery aur collection entry', 'Full mobile app for plant, delivery and collection entries', 'पूरा मोबाइल ऐप — प्लांट, डिलीवरी और वसूली एंट्री'), SUP, TRIAL15]),
         dict(id='multi', contact=True, name=('Kai desktop / plant', 'Several desktops / plants', 'कई डेस्कटॉप / प्लांट'), dev=('Aapke setup ke hisaab se', 'Priced for your setup', 'आपके सेटअप के हिसाब से'), price=None, mrp=None, monthly=None,
              feat=[SUP, TRIAL15])],
  plans_note=('Growth aur Full Control ke mobile apps jald aa rahe hain. Desktop Only abhi available hai.', 'Growth and Full Control mobile apps are coming soon. Desktop Only is available now.', 'Growth और Full Control के मोबाइल ऐप जल्द आ रहे हैं। Desktop Only अभी उपलब्ध है।'),
  plan_cta=('WhatsApp pe lo', 'Get it on WhatsApp', 'WhatsApp पर लें'),
  steps=[(('WhatsApp karo', 'WhatsApp us', 'WhatsApp करें'), ('“Processing Flow chahiye” likh ke bhejo.', 'Send “I want Processing Flow”.', '“Processing Flow चाहिए” लिखकर भेजें।')),
         (('Setup file lo', 'Get the setup file', 'सेटअप फ़ाइल लें'), ('Hum WhatsApp pe setup file bhejenge. 15 din free chalao.', 'We send the setup file on WhatsApp. Use it free for 15 days.', 'हम WhatsApp पर सेटअप फ़ाइल भेजेंगे। 15 दिन फ़्री चलाएँ।')),
         (('Install karo', 'Install', 'इंस्टॉल करें'), ('Double click — ho gaya. Setup mein hum WhatsApp pe saath hain.', 'Double-click and you are done. We help on WhatsApp during setup.', 'डबल क्लिक — हो गया। सेटअप में हम WhatsApp पर साथ हैं।')),
         (('Plan lo', 'Pick a plan', 'प्लान लें'), ('Pasand aaye toh UPI se payment. Data wahi rahega.', 'Like it? Pay by UPI. Your data stays.', 'पसंद आए तो UPI से पेमेंट। डेटा वही रहेगा।'))],
  faq=[(('Kya yeh FSSAI certified hai?', 'Is it FSSAI certified?', 'क्या यह FSSAI सर्टिफ़ाइड है?'), ('FSSAI software ko certify nahi karta. PPF FSSAI compliance ke liye bana hai: FSSAI audit mein jo registers, labels aur records maange jaate hain, woh sab rakhta hai.', 'FSSAI does not certify software. PPF is built for FSSAI compliance: it keeps the registers, labels and records an FSSAI audit asks for.', 'FSSAI सॉफ़्टवेयर को सर्टिफ़ाई नहीं करता। PPF FSSAI अनुपालन के लिए बना है: FSSAI ऑडिट में जो रजिस्टर, लेबल और रिकॉर्ड माँगे जाते हैं, वह सब रखता है।')),
       (('Kya mera data online jaata hai?', 'Does my data go online?', 'क्या मेरा डेटा ऑनलाइन जाता है?'), ('Nahi. Desktop Only pe data aapke computer pe encrypted rehta hai, backup aapke chune folder ya USB drive mein.', 'No. On Desktop Only, data stays encrypted on your computer, with backups to a folder or USB drive you choose.', 'नहीं। Desktop Only पर डेटा आपके कंप्यूटर पर एन्क्रिप्टेड रहता है, बैकअप आपके चुने फ़ोल्डर या USB ड्राइव में।')),
       (('Job work ke liye chalega?', 'Does it work for job work?', 'क्या जॉब वर्क के लिए चलेगा?'), ('Haan: apni bikri, job work ya dono — har client ka alag rate.', 'Yes: own sales, job work or both, with separate rates per client.', 'हाँ: अपनी बिक्री, जॉब वर्क या दोनों — हर क्लाइंट का अलग रेट।')),
       (('GST codes?', 'GST codes?', 'GST कोड?'), ('Poori tarah configurable. Codes aur rates apne CA se confirm karo.', 'Fully configurable. Confirm the codes and rates with your CA.', 'पूरी तरह कॉन्फ़िगर करने योग्य। कोड और रेट अपने CA से कन्फ़र्म करें।')),
       (('Trial?', 'Trial?', 'ट्रायल?'), ('Poore desktop app pe 15 din free. Koi payment nahi.', '15 days free on the full desktop app. No payment needed.', 'पूरे डेस्कटॉप ऐप पर 15 दिन फ़्री। कोई पेमेंट नहीं।'))],
  cta_title=('Ready ho? WhatsApp karo — install tak poori madad.', 'Ready? WhatsApp us — we help you all the way to install.', 'तैयार हैं? WhatsApp करें — इंस्टॉल तक पूरी मदद।'),
  cta_btn=('15 din free trial shuru karo', 'Start 15-day free trial', '15 दिन फ़्री ट्रायल शुरू करें'),
 )


def logo_src(p):
    v = '?v=2' if p['slug'] in ('poultry-retailer-flow', 'poultry-farmer-flow') else ''
    return f'/assets/logos/{p["slug"]}.webp{v}', (154 if p['slug'] == 'poultry-trader-flow' else 144)


def head(title, desc, canonical, ld, image=None, extra_css=()):
    og_img = f'<meta property="og:image" content="{SITE}{image}">' if image else ''
    css = ''.join(f'<link rel="stylesheet" href="{c}">' for c in extra_css)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM}');</script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
{og_img}
<!--pt:head-->
<!--/pt:head-->
<link rel="stylesheet" href="/assets/product.css?v={CSS_V}">{css}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace('<', chr(92) + 'u003c')}</script>
</head>
<body>
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!--pt:header-->
<!--/pt:header-->
'''


TAIL = '''<!--pt:footer-->
<!--/pt:footer-->
{script}
</body>
</html>
'''

VIDEO_JS = '''<script>
(function(){var v=document.querySelector('.p-video[data-id]');if(!v)return;
function go(){var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+v.getAttribute('data-id')+'?autoplay=1&rel=0';
f.allow='autoplay; encrypted-media; picture-in-picture';f.allowFullscreen=true;f.title=v.getAttribute('aria-label')||'Demo video';
v.innerHTML='';v.appendChild(f);v.removeAttribute('role');v.removeAttribute('tabindex');window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'demo_video_play'});}
v.addEventListener('click',go,{once:true});v.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();go();}});})();
</script>'''


def tabs(active):
    out = []
    for k in ('trader', 'retailer', 'farmer', 'processing'):
        p = PRODUCTS[k]
        cur = ' aria-current="page"' if k == active else ''
        w = p['short'].replace(' Flow', '')
        out.append(f'<a href="/software/{p["slug"]}/"{cur}>{w}<span class="p-tab-f"> Flow</span></a>')
    return '<nav class="p-tabs" aria-label="Software">' + ''.join(out) + '</nav>'


def plan_card(k, i, pl, p):
    pre = f'{k}_pl{i}'
    pop = pl.get('pop')
    if pl.get('contact'):
        feats = ''.join(f'<li>{TICK}{t(f"{pre}_f{j}", f)}</li>' for j, f in enumerate(pl['feat']))
        return f'''<article class="p-plan">
<h3>{t(pre + "_name", pl["name"], "span")}</h3>
{t(pre + "_dev", pl["dev"], "span", 'class="p-dev"')}
<ul>{feats}</ul>
<a class="p-btn" href="{wa(f'Hi, I need {p["name"]} for several desktops / plants.')}" rel="nofollow">{WA_ICON}{t(k + "_cta2", p["cta2"])}</a>
</article>'''
    badge = t(f'sw_popular', POPULAR, 'span', 'class="p-pop"') if pop else ''
    if pl['monthly']:
        monthly = (f'<div class="p-mon"><b>+ ₹{pl["monthly"]}{t("sw_per_month", PER_MONTH)}</b>'
                   f'{t(pre + "_mnote", pl["mnote"], "span")}</div>')
    else:
        monthly = f'<div class="p-mon none"><b>{t("sw_no_monthly", NO_MONTHLY)}</b>{t("sw_lifetime", LIFETIME, "span")}</div>'
    feats = ''.join(f'<li>{TICK}{t(f"{pre}_f{j}", f)}</li>' for j, f in enumerate(pl['feat']))
    name_en = pl['name'][1]
    href = wa(f'Hi, I want {p["name"]} — {name_en} plan.') if k in ('trader', 'processing') else wa(p['cta1_wa'])
    cta = p['plan_cta']
    return f'''<article class="p-plan{' pop' if pop else ''}">{badge}
<h3>{t(pre + "_name", pl["name"], "span")}</h3>
{t(pre + "_dev", pl["dev"], "span", 'class="p-dev"')}
<div class="p-price"><b>₹{pl["price"]}</b><s>₹{pl["mrp"]}</s></div>
{t("sw_once", ONCE, "span", 'class="p-once"')}
{monthly}
<ul>{feats}</ul>
<a class="p-btn{' or' if pop else ''}" href="{href}" rel="nofollow">{WA_ICON}{t(k + "_plan_cta", cta)}</a>
</article>'''


def product_page(k):
    p = PRODUCTS[k]
    phone = p['kind'] == 'phone'
    ls = f' data-ls="{p["langs"]}"' if p.get('langs') else ''
    canonical = f'{SITE}/software/{p["slug"]}/'
    shots = [z[2] for z in p.get('zig', [])] + [g[0] for g in p.get('gallery', [])]
    prices = [int(pl['price'].replace(',', '')) for pl in p['plans'] if pl['price']]
    ld = {'@context': 'https://schema.org', '@type': 'SoftwareApplication', 'name': p['name'], 'applicationCategory': 'BusinessApplication',
          'operatingSystem': p.get('os') or ('Windows, Android' if k == 'trader' else 'Android'), 'url': canonical, 'description': p['desc'],
          'offers': {'@type': 'AggregateOffer', 'priceCurrency': 'INR', 'lowPrice': min(prices), 'highPrice': max(prices), 'offerCount': len(prices)},
          'publisher': {'@type': 'Organization', 'name': 'PoultryTrading', 'url': SITE + '/'}}
    if shots:
        ld['screenshot'] = [SITE + s for s in shots[:6]]
    out = head(p['title'], p['desc'], canonical, ld, p.get('og') or p['hero'])
    hw, hh = p.get('hero_wh', (0, 0))
    lsrc, lw = logo_src(p)
    hero_img = f'<img class="p-hero-img" src="{p["hero"]}"{ls} width="{hw}" height="{hh}" alt="{html.escape(p["name"])}" fetchpriority="high">' if p.get('hero') else ''
    who = t(k + "_who", p["who"], "p", 'class="p-who"') if p.get('who') else ''
    cta2 = (f'<a class="p-btn ghost big" href="{wa(p["cta2_wa"])}" rel="nofollow">{WA_ICON}{t(k + "_cta2", p["cta2"])}</a>' if p.get('cta2')
            else f'<a class="p-btn ghost big" href="#plans">{t("sw_see_plans", ("Plans dekho ↓", "See plans ↓", "प्लान देखें ↓"))}</a>')
    out += f'''<main id="main">
<section class="p-hero{' phone' if phone else ''}">
<div class="p-wrap">{tabs(k)}</div>
<div class="p-wrap p-hero-in{'' if hero_img else ' solo'}">
<div class="p-hero-txt">
<img class="p-hero-logo" src="{lsrc}" alt="" width="{lw}" height="64">
<p class="p-status"><i></i>{t(k + "_status", p["status"])}</p>
<h1>{p["name"]}</h1>
{t(k + "_sub", p["sub"], "p", 'class="p-sub"')}
{who}
<div class="p-ctas"><a class="p-btn or big" href="{wa(p["cta1_wa"])}" rel="nofollow">{WA_ICON}{t(k + "_cta1", p["cta1"])}</a>{cta2}</div>
{t(k + "_trial", p["trial"], "p", 'class="p-trial"')}
</div>
{hero_img}
</div>
</section>
'''
    if p.get('video'):
        out += f'''<section class="p-wrap p-sec p-vsec">
<h2 class="c">{t("sw_video_h", ("Pehle dekho, phir lo", "Watch first, then decide", "पहले देखें, फिर लें"))}</h2>
{t("sw_video_p", ("Poora demo video — software kaise chalta hai.", "The full demo video — how the software works.", "पूरा डेमो वीडियो — सॉफ़्टवेयर कैसे चलता है।"), "p", 'class="c p-lead"')}
<div class="p-video" data-id="{p["video"]}" role="button" tabindex="0" aria-label="{reg("sw_video_play", ("Demo video chalao", "Play the demo video", "डेमो वीडियो चलाएँ"))}" data-t-aria="sw_video_play">
<img src="https://i.ytimg.com/vi/{p["video"]}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360"><span class="p-play" aria-hidden="true"><svg width="34" height="34" viewBox="0 0 24 24" fill="#fff"><path d="M8 5v14l11-7z"/></svg></span></div>
</section>
'''
    rows = ''
    for i, (ti, tx, img) in enumerate(p.get('zig', [])):
        rows += f'''<div class="p-zig{' rev' if i % 2 else ''}">
<div class="p-zig-txt"><span class="p-num">{i + 1}</span>{t(f"{k}_z{i}_h", ti, "h3")}{t(f"{k}_z{i}_p", tx, "p")}</div>
<img src="{img}"{ls} alt="{reg(f"{k}_z{i}_h", ti)}" data-t-alt="{k}_z{i}_h" loading="lazy" class="{'ph' if phone else 'dt'}">
</div>
'''
    cards = ''.join(f'<div class="p-card">{t(f"{k}_c{i}_h", a, "h3")}{t(f"{k}_c{i}_p", b, "p")}</div>' for i, (a, b) in enumerate(p['cards']))
    also = ''
    if p.get('also'):
        also = (f'<div class="p-also">{t(k + "_also_h", p["also_h"], "h3")}<ul>'
                + ''.join(f'<li>{TICK}{t(f"{k}_al{i}", a)}</li>' for i, a in enumerate(p['also'])) + '</ul></div>')
    lead = t("sw_what_p", ("Asli app ke asli screens.", "Real screens from the real app.", "असली ऐप की असली स्क्रीन।"), "p", 'class="p-lead"') if rows else ''
    out += f'''<section class="p-wrap p-sec">
{t("sw_what_h", ("Kya kaam aata hai?", "What it does", "क्या काम आता है?"), "h2")}
{lead}
{f'<div class="p-zigs">{rows}</div>' if rows else ''}
<div class="p-cards{'' if rows else ' top'}">{cards}</div>
{also}
</section>
'''
    figs = ''.join(f'<figure><img src="{img}"{ls} alt="{reg(f"{k}_g{i}", cap)}" data-t-alt="{k}_g{i}" loading="lazy">{t(f"{k}_g{i}", cap, "figcaption")}</figure>' for i, (img, cap) in enumerate(p.get('gallery', [])))
    if p.get('gallery'):
        out += f'''<section class="p-dark">
<div class="p-wrap p-sec">
<div class="p-gal-h">{t("sw_gal_h", ("Aur screens dekho", "More screens", "और स्क्रीन देखें"), "h2")}{t("sw_swipe", ("Swipe karo →", "Swipe →", "स्वाइप करें →"), "span")}</div>
<div class="p-gal{' phone' if phone else ''}" tabindex="0" role="region" aria-label="Screens">{figs}</div>
</div>
</section>
'''
    if p.get('game'):
        out += f'''<section class="p-wrap p-sec">
<div class="p-game">
<div class="p-game-txt"><span class="p-game-ico">{PAD}</span><span><strong>{t("sw_game_h", ("Khud try karo — practice game", "Try it yourself — practice game", "ख़ुद आज़माएँ — प्रैक्टिस गेम"))}</strong>{t(k + "_game", p["game"])}</span></div>
<a class="p-btn big" href="{wa(f"Hi, please send me the practice game link for {p['name']}.")}" rel="nofollow">{WA_ICON}{t("sw_game_btn", ("Game ka link mangao", "Get the game link", "गेम का लिंक मँगाएँ"))}</a>
</div>
</section>
'''
    plans = ''.join(plan_card(k, i, pl, p) for i, pl in enumerate(p['plans']))
    out += f'''<section class="p-wrap p-sec" id="plans">
{t("sw_plans_h", ("Plans", "Plans", "प्लान"), "h2")}
{t(k + "_plans_sub", p["plans_sub"], "p", 'class="p-lead"')}
<div class="p-plans n{len(p["plans"])}">{plans}</div>
<p class="p-note">{t(k + "_plans_note", p["plans_note"])} {t("sw_terms_pre", ("Poori sharten:", "Full terms:", "पूरी शर्तें:"))} <a href="/software-terms/" data-t="ft_software_terms">Software terms</a></p>
</section>
'''
    steps = ''.join(f'<li><span class="p-num n">{i + 1}</span>{t(f"{k}_s{i}_h", a, "strong")}{t(f"{k}_s{i}_p", b)}</li>' for i, (a, b) in enumerate(p['steps']))
    faqs = ''.join(f'<details>{t(f"{k}_q{i}", q, "summary")}{t(f"{k}_a{i}", a, "p")}</details>' for i, (q, a) in enumerate(p['faq']))
    out += f'''<section class="p-wrap p-sec">
{t("sw_steps_h", ("Shuru kaise karein?", "How to start", "शुरू कैसे करें?"), "h2")}
<ol class="p-steps">{steps}</ol>
</section>
<section class="p-wrap p-sec p-faq">
{t("sw_faq_h", ("Aksar poochhe jaane wale sawal", "Frequently asked questions", "अक्सर पूछे जाने वाले सवाल"), "h2")}
<div>{faqs}</div>
</section>
<section class="p-band">
<div class="p-wrap">{t(k + "_cta_title", p["cta_title"], "h2")}<a class="p-btn dark big" href="{wa(p["cta1_wa"])}" rel="nofollow">{WA_ICON}{t(k + "_cta_btn", p["cta_btn"])}</a></div>
</section>
</main>
'''
    out += TAIL.format(script=VIDEO_JS if p.get('video') else '')
    return out


def index_page():
    canonical = f'{SITE}/software/'
    ld = {'@context': 'https://schema.org', '@type': 'ItemList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'url': f'{SITE}/software/{PRODUCTS[k]["slug"]}/', 'name': PRODUCTS[k]['name']}
        for i, k in enumerate(('trader', 'retailer', 'farmer', 'processing'))]}
    out = head('Poultry Software for Traders, Retail Shops, Farms and Processing Plants | PoultryTrading',
               'Billing and accounts software for poultry: Trader Flow for wholesale traders (Windows + Android), Retailer Flow for chicken shops, Farmer Flow for broiler farms (Android, 30-day free trial) and Processing Flow for processing plants (Windows, 15-day free trial).',
               canonical, ld)
    who = {'trader': (('Wholesale trader ke liye', 'For wholesale traders', 'होलसेल ट्रेडर के लिए'), ('Bill, lorry, shrinkage, party khata, reports.', 'Billing, lorries, shrinkage, party ledger, reports.', 'बिल, लॉरी, श्रिंकेज, पार्टी खाता, रिपोर्ट।'), ('Windows + Android', 'Windows + Android', 'Windows + Android')),
           'retailer': (('Chicken dukaan ke liye', 'For chicken shops', 'चिकन दुकान के लिए'), ('Bikri, kaati, stock, customer khata.', 'Sales, cutting, stock, customer credit.', 'बिक्री, कटाई, स्टॉक, ग्राहक खाता।'), ('Android · 30 din free', 'Android · 30 days free', 'Android · 30 दिन फ़्री')),
           'processing': (('Processing plant ke liye', 'For processing plants', 'प्रोसेसिंग प्लांट के लिए'), ('Chicken processing, cutting aur packing plant ke liye software', 'Software for chicken processing, cutting and packing plants', 'चिकन प्रोसेसिंग, कटिंग और पैकिंग प्लांट के लिए सॉफ़्टवेयर'), ('Windows desktop (Growth aur Full Control mein mobile apps)', 'Windows desktop (mobile apps in Growth and Full Control)', 'Windows डेस्कटॉप (Growth और Full Control में मोबाइल ऐप)')),
           'farmer': (('Broiler farm ke liye', 'For broiler farms', 'ब्रॉयलर फ़ार्म के लिए'), ('Daily entry, daana, vaccine, batch hisaab.', 'Daily entry, feed, vaccines, batch accounts.', 'रोज़ की एंट्री, दाना, वैक्सीन, बैच हिसाब।'), ('Android · 30 din free', 'Android · 30 days free', 'Android · 30 दिन फ़्री'))}
    cards = ''
    for k in ('trader', 'retailer', 'farmer', 'processing'):
        p = PRODUCTS[k]
        a, b, c = who[k]
        low = min((x for x in p['plans'] if x['price']), key=lambda x: int(x['price'].replace(',', '')))
        lsrc, lw = logo_src(p)
        cls = ' phone' if p['kind'] == 'phone' else ''
        lsa = f' data-ls="{p["langs"]}"' if p.get('langs') else ''
        img = (f'<span class="p-app-img{cls}"><img src="{p["hero"]}"{lsa} alt="" loading="lazy"></span>' if p.get('hero')
               else f'<span class="p-app-img logo"><img src="{p["og"]}" alt="{p["name"]}" loading="lazy"></span>')
        ls = f' data-ls="{p["langs"]}"' if p.get('langs') else ''
        cards += f'''<a class="p-app" href="/software/{p["slug"]}/">
{img}
<span class="p-app-txt">{'' if not p.get('hero') else f'<img class="p-logo" src="{lsrc}" alt="{p["name"]}" width="{lw}" height="64">'}
{t(f"swi_{k}_who", a, "strong")}{t(f"swi_{k}_what", b)}{t(f"swi_{k}_tag", c, "span", 'class="p-tag"')}{t("h_trial15", ("15 din free trial — koi payment nahi", "15-day free trial, no payment", "15 दिन फ़्री ट्रायल — कोई पेमेंट नहीं"), "span", 'class="p-tag g"') if k == 'processing' else ''}
<span class="p-from">₹{low["price"]} <s>₹{low["mrp"]}</s> {t("h_from", ("se shuru", "onwards", "से शुरू"))}</span>
<span class="p-more">{t("h_view_plans", ("Plans dekho", "View plans", "प्लान देखें")) if k == "processing" else t("h_see", ("Dekho", "See", "देखें"))} →</span></span>
</a>'''
    out += f'''<main id="main">
<section class="p-hero">
<div class="p-wrap p-hero-in solo">
<div class="p-hero-txt">
{t("swi_h1", ("Poultry business ka software", "Software for poultry businesses", "पोल्ट्री बिज़नेस का सॉफ़्टवेयर"), "h1")}
{t("swi_sub", ("Trader, chicken dukaan, broiler farm aur processing plant — sabke liye alag software. Bill, udhaar aur roz ka hisaab, bina jhanjhat.", "Separate software for traders, chicken shops, broiler farms and processing plants. Billing, credit and daily accounts, made simple.", "ट्रेडर, चिकन दुकान, ब्रॉयलर फ़ार्म और प्रोसेसिंग प्लांट — सबके लिए अलग सॉफ़्टवेयर। बिल, उधार और रोज़ का हिसाब, बिना झंझट।"), "p", 'class="p-sub"')}
</div>
</div>
</section>
<section class="p-wrap p-sec"><div class="p-apps">{cards}</div>
<p class="p-note">{t("swi_note", ("Sab plans mein 6 mahine WhatsApp support. Directory free hai —", "Every plan includes 6 months of WhatsApp support. The directory is free —", "सभी प्लान में 6 महीने WhatsApp सपोर्ट। डायरेक्टरी फ़्री है —"))} <a href="/directory/" data-t="l_browse">Browse the directory</a></p>
</section>
</main>
'''
    out += TAIL.format(script='')
    return out


def main():
    pages = {'software': index_page()}
    for k in PRODUCTS:
        pages[f'software/{PRODUCTS[k]["slug"]}'] = product_page(k)
    for path, body in pages.items():
        (ROOT / 'public' / path / 'index.html').write_text(body, encoding='utf-8', newline='\n')
    for i, lang in enumerate(('hinglish', 'en', 'hi')):
        p = ROOT / 'public' / 'assets' / 'i18n' / f'{lang}.json'
        d = json.loads(p.read_text(encoding='utf-8'))
        d.update({k: v[i] for k, v in STR.items()})
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')
    print(len(pages), 'pages;', len(STR), 'strings merged into hinglish, en, hi')


main()
