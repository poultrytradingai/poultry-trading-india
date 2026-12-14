"""Enquiries board and enquiry forms (P4) strings: Hinglish, English, Hindi.
Other languages fall back to English until P7.
Run from the repo root:  python -X utf8 tools/i18n_p4.py
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

# key: (hinglish, en, hi)
S = {
 'e_h1': ('Live enquiries', 'Live enquiries', 'लाइव पूछताछ'),
 'e_sub': ('Kisi ko kuch chahiye ya bechna hai — seedha WhatsApp pe jawab do. Post karna free hai.',
           'Someone needs something, or has something to sell — reply directly on WhatsApp. Posting is free.',
           'किसी को कुछ चाहिए या बेचना है — सीधे WhatsApp पर जवाब दें। पोस्ट करना फ़्री है।'),
 'e_buy': ('Chahiye', 'Wanted', 'चाहिए'),
 'e_sell': ('Bechna hai', 'For sale', 'बेचना है'),
 'e_post_cta': ('+ Enquiry post karo', '+ Post an enquiry', '+ पूछताछ पोस्ट करें'),
 'e_scope': ('Area', 'Area', 'क्षेत्र'),
 'e_scope_all': ('Sab', 'All', 'सभी'),
 'e_scope_local': ('Local', 'Local', 'लोकल'),
 'e_scope_ie': ('Import / export', 'Import / export', 'इम्पोर्ट / एक्सपोर्ट'),
 'e_search_ph': ('Product ya jagah dhoondo', 'Search product or place', 'प्रोडक्ट या जगह खोजें'),
 'e_form_h': ('Enquiry post karo — free', 'Post an enquiry — free', 'पूछताछ पोस्ट करें — फ़्री'),
 'e_what': ('Kya?', 'What?', 'क्या?'),
 'e_qty': ('Kitna?', 'How much?', 'कितना?'),
 'e_qty_ph': ('e.g. 5,000 birds, 100 bags', 'e.g. 5,000 birds, 100 bags', 'जैसे 5,000 पक्षी, 100 बोरी'),
 'e_name': ('Aapka naam', 'Your name', 'आपका नाम'),
 'e_details': ('Details', 'Details', 'विवरण'),
 'e_submit': ('Post karo', 'Post enquiry', 'पोस्ट करें'),
 'e_note': ('Aapki enquiry bina naam aur number ke dikhegi. Contact sirf sign-in members dekh sakte hain.',
            'Your enquiry shows without your name or number. Only signed-in members can see your contact.',
            'आपकी पूछताछ बिना नाम और नंबर के दिखेगी। संपर्क सिर्फ़ साइन-इन सदस्य देख सकते हैं।'),
 'e_ie_q': ('Import ya export?', 'Import or export?', 'इम्पोर्ट या एक्सपोर्ट?'),
 'e_ie_link': ('Poora import / export form bharo →', 'Use the full import / export form →', 'पूरा इम्पोर्ट / एक्सपोर्ट फ़ॉर्म भरें →'),
 'e_ok_p': ('Aapki enquiry post ho gayi. Kuch minute mein board pe dikhegi.',
            'Your enquiry is posted. It appears on this board within a few minutes.',
            'आपकी पूछताछ पोस्ट हो गई। कुछ मिनट में बोर्ड पर दिखेगी।'),
 'e_ok_btn': ('Enquiries dekho', 'See enquiries', 'पूछताछ देखें'),
 'e_results': ('live enquiries', 'live enquiries', 'लाइव पूछताछ'),
 'e_reply': ('WhatsApp pe jawab do', 'Reply on WhatsApp', 'WhatsApp पर जवाब दें'),
 'e_empty': ('Abhi yahan koi enquiry nahi. Pehli aap post karo — free hai.',
             "No enquiries here yet. Post the first one — it's free.",
             'अभी यहाँ कोई पूछताछ नहीं। पहली आप पोस्ट करें — फ़्री है।'),
 'e_error': ('Enquiries load nahi hui. Page refresh karo.', 'Could not load enquiries. Please refresh.', 'पूछताछ लोड नहीं हुई। पेज रिफ़्रेश करें।'),
 'e_min': ('min pehle', 'min ago', 'मिनट पहले'),
 'e_hr': ('ghante pehle', 'h ago', 'घंटे पहले'),
 'e_day': ('din pehle', 'd ago', 'दिन पहले'),

 'eq_ie_h1': ('Import / export enquiry post karo', 'Post an import / export enquiry', 'इम्पोर्ट / एक्सपोर्ट पूछताछ पोस्ट करें'),
 'eq_ie_intro': ('Doosre desh se kharidna ya bechna hai? Apni zaroorat post karo. Board pe bina naam ke dikhegi; contact sirf verified members ko.',
                 'Buying or selling poultry products across borders? Post your requirement. It shows on the enquiries board without your name; your contact is shown only to verified members.',
                 'दूसरे देश से ख़रीदना या बेचना है? अपनी ज़रूरत पोस्ट करें। बोर्ड पर बिना नाम के दिखेगी; संपर्क सिर्फ़ वेरिफ़ाइड सदस्यों को।'),
 'eq_lt_h1': ('Local enquiry post karo', 'Post a local trade enquiry', 'लोकल पूछताछ पोस्ट करें'),
 'eq_lt_intro': ('Apne desh mein kharidna ya bechna hai? Zaroorat post karo. Board pe bina naam ke dikhegi; contact sirf verified members ko.',
                 'Buying or selling within your country? Post your requirement. It shows on the enquiries board without your name; your contact is shown only to verified members.',
                 'अपने देश में ख़रीदना या बेचना है? ज़रूरत पोस्ट करें। बोर्ड पर बिना नाम के दिखेगी; संपर्क सिर्फ़ वेरिफ़ाइड सदस्यों को।'),
 'eq_iam': ('Main hoon', 'I am a', 'मैं हूँ'),
 'eq_iwant': ('Mujhe', 'I want to', 'मुझे'),
 'eq_buyer': ('Kharidne wala (buyer)', 'Buyer', 'ख़रीदार'),
 'eq_seller': ('Bechne wala (seller)', 'Seller', 'विक्रेता'),
 'eq_product': ('Product', 'Product', 'प्रोडक्ट'),
 'eq_quantity': ('Kitna (unit ke saath)', 'Quantity (with unit)', 'मात्रा (यूनिट के साथ)'),
 'eq_origin': ('Kahan se (desh)', 'Origin country', 'कहाँ से (देश)'),
 'eq_dest': ('Kahan tak (desh)', 'Destination country', 'कहाँ तक (देश)'),
 'eq_incoterms': ('Incoterms', 'Incoterms', 'इनकोटर्म्स'),
 'eq_timeline': ('Kab tak', 'Timeline', 'कब तक'),
 'eq_certs': ('Zaroori certificates', 'Certifications needed', 'ज़रूरी सर्टिफ़िकेट'),
 'eq_company': ('Company', 'Company', 'कंपनी'),
 'eq_phone': ('Phone / WhatsApp', 'Phone / WhatsApp', 'फ़ोन / WhatsApp'),
 'eq_price': ('Expected rate', 'Price expectation', 'अपेक्षित रेट'),
 'eq_why_h': ('Kaise kaam karta hai', 'How it works', 'कैसे काम करता है'),
 'eq_why1': ('Free post karo', 'Post free', 'फ़्री पोस्ट करें'),
 'eq_why1d': ('Enquiry post karne ka koi charge nahi.', 'No charge to post an enquiry.', 'पूछताछ पोस्ट करने का कोई चार्ज नहीं।'),
 'eq_why2': ('Aapka number private', 'Your number stays private', 'आपका नंबर निजी रहेगा'),
 'eq_why2d': ('Board pe sirf product, quantity aur jagah dikhti hai.', 'The board shows only the product, quantity and place.', 'बोर्ड पर सिर्फ़ प्रोडक्ट, मात्रा और जगह दिखती है।'),
 'eq_why3': ('Members seedha jawab dete hain', 'Members reply directly', 'सदस्य सीधे जवाब देते हैं'),
 'eq_why3d': ('Sign-in buyers aur sellers aapko WhatsApp karte hain.', 'Signed-in buyers and sellers contact you on WhatsApp.', 'साइन-इन ख़रीदार और विक्रेता आपको WhatsApp करते हैं।'),
 'eq_to_lt': ('Apne desh mein kharid-bikri? Local form bharo', 'Buying or selling in your own country? Use the local form', 'अपने देश में ख़रीद-बिक्री? लोकल फ़ॉर्म भरें'),
 'eq_to_ie': ('Import ya export? Import / export form bharo', 'Import or export? Use the import / export form', 'इम्पोर्ट या एक्सपोर्ट? इम्पोर्ट / एक्सपोर्ट फ़ॉर्म भरें'),
}

for i, lang in enumerate(('hinglish', 'en', 'hi')):
    p = ROOT / 'public' / 'assets' / 'i18n' / f'{lang}.json'
    d = json.loads(p.read_text(encoding='utf-8'))
    d.update({k: v[i] for k, v in S.items()})
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')
print('merged', len(S), 'keys into hinglish, en, hi')
