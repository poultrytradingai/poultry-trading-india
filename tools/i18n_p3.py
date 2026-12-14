"""Directory, listing page and list-your-business form (P3) strings.

Hinglish, English and Hindi here; the other 10 languages fall back to English until P7.
Run from the repo root:  python -X utf8 tools/i18n_p3.py
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

# key: (hinglish, en, hi)
S = {
 'd_h1': ('Poultry Business Directory', 'Poultry Business Directory', 'पोल्ट्री बिज़नेस डायरेक्टरी'),
 'd_sub': ('Hatchery, farm, feed, dawai, trader, trainer — India aur duniya bhar se. List karna free hai.',
           'Hatcheries, farms, feed, vets, traders, trainers — from India and worldwide. Free to list.',
           'हैचरी, फ़ार्म, फ़ीड, दवाई, ट्रेडर, ट्रेनर — भारत और दुनिया भर से। लिस्ट करना फ़्री है।'),
 'd_country': ('Desh', 'Country', 'देश'),
 'd_all_countries': ('Sab desh', 'All countries', 'सभी देश'),
 'd_all': ('Sab', 'All', 'सभी'),
 'd_loading': ('Load ho raha hai…', 'Loading…', 'लोड हो रहा है…'),
 'd_verified_only': ('Sirf verified', 'Verified only', 'सिर्फ़ वेरिफ़ाइड'),
 'd_sort': ('Kram', 'Sort', 'क्रम'),
 'd_sort_new': ('Naye pehle', 'Newest first', 'नए पहले'),
 'd_sort_az': ('Naam A–Z', 'Name A–Z', 'नाम A–Z'),
 'd_more': ('Aur dikhao', 'Show more', 'और दिखाएँ'),
 'd_results': ('results', 'results', 'नतीजे'),
 'd_bdg_verified': ('Verified', 'Verified', 'वेरिफ़ाइड'),
 'd_bdg_unverified': ('Unverified', 'Unverified', 'अनवेरिफ़ाइड'),
 'd_bdg_featured': ('Featured', 'Featured', 'फ़ीचर्ड'),
 'd_bdg_new': ('Naya', 'New', 'नया'),
 'd_bdg_trainer': ('Trainer', 'Trainer', 'ट्रेनर'),
 'd_contact': ('Contact dekho', 'See contact', 'संपर्क देखें'),
 'd_details': ('Details', 'Details', 'विवरण'),
 'd_empty': ('Yahan abhi kuch nahi mila.', 'Nothing found here yet.', 'यहाँ अभी कुछ नहीं मिला।'),
 'd_empty_link': ('Apna business free list karo', 'List your business free', 'अपना बिज़नेस फ़्री लिस्ट करें'),
 'd_error': ('Listings load nahi hui. Page refresh karo.', 'Could not load listings. Please refresh.', 'लिस्टिंग लोड नहीं हुई। पेज रिफ़्रेश करें।'),

 'l_nf_h1': ('Listing nahi mili', 'Listing not found', 'लिस्टिंग नहीं मिली'),
 'l_nf_p': ('Yeh business directory mein nahi hai, ya hata diya gaya.', 'This business is not in the directory, or it was removed.', 'यह बिज़नेस डायरेक्टरी में नहीं है, या हटा दिया गया।'),
 'l_browse': ('Directory dekho', 'Browse the directory', 'डायरेक्टरी देखें'),
 'l_contact_h': ('Contact details', 'Contact details', 'संपर्क विवरण'),
 'l_contact_p': ('Contact details sirf sign-in members ko dikhte hain. Google se free sign in karo — phone aur WhatsApp number dikh jayega.',
                 'Contact details are shown to signed-in members only. Sign in free with Google to see the phone and WhatsApp number.',
                 'संपर्क विवरण सिर्फ़ साइन-इन सदस्यों को दिखते हैं। Google से फ़्री साइन इन करें — फ़ोन और WhatsApp नंबर दिख जाएगा।'),
 'l_own_h': ('Yeh aapka business hai?', 'Is this your business?', 'क्या यह आपका बिज़नेस है?'),
 'l_own_p': ('Listing free mein add ya update karo — buyers seedha aap tak.', 'Add or update your listing free — buyers find you directly.', 'लिस्टिंग फ़्री में जोड़ें या अपडेट करें — ग्राहक सीधे आप तक।'),

 'lf_h1': ('Apna business free list karo', 'List your business free', 'अपना बिज़नेस फ़्री लिस्ट करें'),
 'lf_sub': ('Hatchery, farm, feed, dawai, trader ya poultry trainer — apni details bharo. Naam, category aur desh turant dikhenge; phone aur email sirf sign-in members ko.',
            'Hatchery, farm, feed, vet, trader or poultry trainer — add your details. Your name, category and country show right away; phone and email are shown only to signed-in members.',
            'हैचरी, फ़ार्म, फ़ीड, दवाई, ट्रेडर या पोल्ट्री ट्रेनर — अपनी जानकारी भरें। नाम, कैटेगरी और देश तुरंत दिखेंगे; फ़ोन और ईमेल सिर्फ़ साइन-इन सदस्यों को।'),
 'lf_what': ('Aap kya karte ho?', 'What do you do?', 'आप क्या करते हैं?'),
 'lf_cat_trainer': ('Poultry trainer / course', 'Poultry trainer / course', 'पोल्ट्री ट्रेनर / कोर्स'),
 'lf_name': ('Business / trainer ka naam', 'Business / trainer name', 'बिज़नेस / ट्रेनर का नाम'),
 'lf_subcat': ('Type', 'Type', 'प्रकार'),
 'lf_pick_first': ('Pehle “Aap kya karte ho?” chuno', 'Choose “What do you do?” first', 'पहले “आप क्या करते हैं?” चुनें'),
 'lf_person': ('Contact person', 'Contact person', 'संपर्क व्यक्ति'),
 'lf_phone': ('WhatsApp number (country code ke saath)', 'WhatsApp number (with country code)', 'WhatsApp नंबर (कंट्री कोड के साथ)'),
 'lf_email': ('Email', 'Email', 'ईमेल'),
 'lf_country': ('Desh', 'Country', 'देश'),
 'lf_select': ('Chuno', 'Select', 'चुनें'),
 'lf_state': ('State', 'State / province', 'राज्य'),
 'lf_city': ('City', 'City', 'शहर'),
 'lf_tr_h': ('Trainer details', 'Trainer details', 'ट्रेनर की जानकारी'),
 'lf_tr_lang': ('Kis bhasha mein sikhate ho', 'Teaching language', 'किस भाषा में सिखाते हैं'),
 'lf_tr_mode': ('Mode', 'Mode', 'तरीका'),
 'lf_tr_online': ('Online', 'Online', 'ऑनलाइन'),
 'lf_tr_offline': ('Offline (aamne-saamne)', 'Offline (in person)', 'ऑफ़लाइन (आमने-सामने)'),
 'lf_tr_both': ('Dono', 'Both', 'दोनों'),
 'lf_tr_link': ('Course link', 'Course link', 'कोर्स लिंक'),
 'lf_optional': ('(optional)', '(optional)', '(वैकल्पिक)'),
 'lf_products': ('Kya bechte ho ya kya sikhate ho?', 'What do you sell or teach?', 'क्या बेचते हैं या क्या सिखाते हैं?'),
 'lf_about': ('Apne baare mein', 'About you', 'अपने बारे में'),
 'lf_about_hint': ('(2–3 line)', '(2–3 lines)', '(2–3 लाइन)'),
 'lf_website': ('Website', 'Website', 'वेबसाइट'),
 'lf_certs': ('Certifications', 'Certifications', 'सर्टिफ़िकेशन'),
 'lf_address': ('Poora pata', 'Full address', 'पूरा पता'),
 'lf_private': ('(private rahega)', '(kept private)', '(निजी रहेगा)'),
 'lf_submit': ('Free listing bhejo', 'Send free listing', 'फ़्री लिस्टिंग भेजें'),
 'lf_note': ('Bhejne par aap hamari', 'By sending, you agree to our', 'भेजने पर आप हमारी'),
 'lf_note2': (' se agree karte ho. Phone aur email sirf sign-in members ko dikhte hain, public nahi.',
              '. Phone and email are shown only to signed-in members, never publicly.',
              ' से सहमत होते हैं। फ़ोन और ईमेल सिर्फ़ साइन-इन सदस्यों को दिखते हैं, सार्वजनिक नहीं।'),
 'lf_ok_h': ('Shukriya!', 'Thank you!', 'धन्यवाद!'),
 'lf_ok_p': ('Aapki listing directory mein aa gayi. Check hone tak "Unverified" dikhegi.',
             'Your listing is in the directory. It shows as Unverified until we check it.',
             'आपकी लिस्टिंग डायरेक्टरी में आ गई। जाँच होने तक "अनवेरिफ़ाइड" दिखेगी।'),
 'lf_why_h': ('Yahan list kyun karein?', 'Why list here?', 'यहाँ लिस्ट क्यों करें?'),
 'lf_why1': ('Bilkul free', 'Completely free', 'बिल्कुल फ़्री'),
 'lf_why1d': ('Listing ka koi charge nahi.', 'No charge for a listing.', 'लिस्टिंग का कोई चार्ज नहीं।'),
 'lf_why2': ('Buyers seedha aapse baat karenge', 'Buyers contact you directly', 'ग्राहक सीधे आपसे बात करेंगे'),
 'lf_why2d': ('Koi beech wala nahi, koi commission nahi.', 'No middleman, no commission.', 'कोई बिचौलिया नहीं, कोई कमीशन नहीं।'),
 'lf_why3': ('Verified badge', 'Verified badge', 'वेरिफ़ाइड बैज'),
 'lf_why3d': ('Details check hone ke baad.', 'After we check your details.', 'जानकारी जाँचने के बाद।'),
 'lf_why4': ('Trainers ka swagat hai', 'Trainers welcome', 'ट्रेनर का स्वागत है'),
 'lf_why4d': ('Seekhne wale farmers aapka course dhoondte hain.', 'Farmers looking to learn find your course.', 'सीखने वाले किसान आपका कोर्स ढूँढते हैं।'),
 'lf_q_wa': ('Sawal? WhatsApp karo', 'Questions? WhatsApp us', 'सवाल? WhatsApp करें'),
}

for i, lang in enumerate(('hinglish', 'en', 'hi')):
    p = ROOT / 'public' / 'assets' / 'i18n' / f'{lang}.json'
    d = json.loads(p.read_text(encoding='utf-8'))
    d.update({k: v[i] for k, v in S.items()})
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')
print('merged', len(S), 'keys into hinglish, en, hi')
