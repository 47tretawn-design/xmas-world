
# ===== add_festivals3 data (5 Dec 2026) =====
import labels as _Lchk  # noqa
CARD_THEMES = {
    "vaisakhi": ((205, 95, 20), (255, 255, 255), (255, 230, 140), "Happy", "Vaisakhi", "wheat"),
    "passover": ((30, 70, 140), (255, 255, 255), (240, 215, 140), "Happy", "Passover", "matzah"),
    "boishakh": ((250, 245, 235), (190, 20, 30), (230, 150, 30), "Shubho", "Noboborsho", "blossom"),
    "puthandu": ((255, 245, 220), (170, 60, 20), (40, 130, 60), "Happy Tamil", "New Year", "pot"),
    "kingsday": ((255, 120, 0), (255, 255, 255), (30, 60, 140), "Happy", "King's Day!", "crowns"),
    "navratri": ((160, 20, 75), (255, 205, 80), (255, 255, 255), "Happy", "Navratri", "dandiya"),
    "roshhashanah": ((40, 90, 60), (255, 255, 255), (240, 200, 80), "Shana", "Tova", "apple"),
    "halloween": ((30, 25, 40), (245, 130, 30), (255, 255, 255), "Happy", "Halloween", "jack"),
    "thanksgiving": ((120, 55, 30), (255, 235, 200), (245, 175, 70), "Happy", "Thanksgiving", "pumpkin"),
    "rakhi": ((0, 110, 120), (255, 255, 255), (255, 200, 80), "Happy Raksha", "Bandhan", "rakhi"),
    "midautumn": ((25, 30, 80), (255, 215, 90), (255, 255, 255), "Happy Mid-Autumn", "Festival", "lantern"),
}
ROWS = [  # (theme, lang, line1, line2, script, sample name)
    ("vaisakhi", "pa", "ਵਿਸਾਖੀ ਦੀਆਂ", "ਲੱਖ ਲੱਖ ਵਧਾਈਆਂ", "punjabi", "Harpreet"),
    ("passover", "he", "חג פסח", "שמח", "hebrew", "Noa"),
    ("boishakh", "bn", "শুভ", "নববর্ষ", "bengali", "Rahim"),
    ("puthandu", "ta", "இனிய தமிழ்", "புத்தாண்டு வாழ்த்துக்கள்", "tamil", "Kavya"),
    ("kingsday", "nl", "Fijne", "Koningsdag!", "latin", "Sanne"),
    ("navratri", "gu", "શુભ", "નવરાત્રી", "gujarati", "Kiran"),
    ("roshhashanah", "he", "שנה", "טובה", "hebrew", "Yael"),
    ("rakhi", "hi", "रक्षाबंधन की", "शुभकामनाएं", "hindi", "Arjun"),
    ("midautumn", "zh", "中秋节", "快乐", "chinese", "Mei"),
    ("midautumn", "ko", "즐거운", "추석 보내세요", "korean", "Min-jun"),
]
LABEL_THEMES = {
    "songkran": ("Songkran", "Happy Songkran", "Malee", (20, 120, 190), (255, 210, 80), (255, 255, 255), (255, 215, 90), "water"),
    "boishakh": ("Pohela Boishakh", "Shubho Noboborsho", "Rahim", (190, 20, 30), (255, 215, 90), (255, 255, 255), (255, 220, 110), "blossom"),
    "puthandu": ("Tamil New Year", "Happy Tamil New Year", "Kavya", (40, 110, 60), (255, 215, 90), (255, 255, 255), (255, 220, 110), "pot"),
    "kingsday": ("King's Day", "Fijne Koningsdag", "Sanne", (230, 100, 0), (255, 255, 255), (255, 255, 255), (255, 240, 200), "crowns"),
    "midautumn": ("Mid-Autumn Festival", "Happy Mid-Autumn Festival", "Mei", (25, 30, 80), (255, 215, 90), (255, 255, 255), (255, 215, 90), "lantern"),
}
SAMPLE_EN = {"vaisakhi": "Harpreet", "passover": "Sarah", "navratri": "Kiran", "roshhashanah": "Daniel", "halloween": "Oliver",
             "thanksgiving": "Emma", "rakhi": "Priya"}
LANGNAME = {"en": "", "pa": "Punjabi", "he": "Hebrew", "bn": "Bengali", "ta": "Tamil", "nl": "Dutch", "gu": "Gujarati", "hi": "Hindi",
            "zh": "Chinese", "ko": "Korean"}

def _c(head, sub, greet, meaning, title, design, about, tags, check, page):
    return dict(head=head, sub=sub, greet=greet, meaning=meaning, title=title, design=design, about=about, tags=tags, check=check, page=page)

C = {
 "vaisakhi_en": _c("Happy Vaisakhi", "14 April 2027", "Happy Vaisakhi", "",
    "Personalised Vaisakhi Card with Name, Happy Vaisakhi Printable Card, Baisakhi Sikh New Year Greeting, Instant Print at Home",
    "Saffron and gold design with ripe wheat sheaves.",
    "Vaisakhi (Baisakhi) is on 14 April 2027 - the Sikh new year and Punjabi harvest festival, with nagar kirtan processions, bhangra and langar.",
    ["vaisakhi card", "baisakhi card", "sikh card", "punjabi card", "happy vaisakhi", "khalsa day"], ("vaisakhi", "card"), "vaisakhi.html"),
 "vaisakhi_pa": _c("Vaisakhi", "Punjabi  •  14 April 2027", "ਵਿਸਾਖੀ ਦੀਆਂ ਲੱਖ ਲੱਖ ਵਧਾਈਆਂ", "Vaisakhi diyan lakh lakh vadhaiyan, warmest Vaisakhi wishes",
    "Personalised Punjabi Vaisakhi Card with Name, Vaisakhi Diyan Vadhaiyan Gurmukhi Printable Card, Sikh New Year, Print at Home",
    "Saffron and gold design with ripe wheat sheaves.",
    "Vaisakhi (Baisakhi) is on 14 April 2027 - the Sikh new year and Punjabi harvest festival.",
    ["vaisakhi card", "punjabi card", "gurmukhi card", "sikh card", "baisakhi card", "punjabi gift"], ("vaisakhi", "card", "punjabi"), "vaisakhi.html"),
 "passover_en": _c("Happy Passover", "From 21 April 2027", "Happy Passover", "",
    "Personalised Passover Card with Name, Happy Passover Printable Card, Pesach Seder Greeting, Jewish Holiday Card, Print at Home",
    "Deep blue and gold design with matzah.",
    "Passover (Pesach) begins at sunset on Wednesday 21 April 2027 with the first Seder.",
    ["passover card", "pesach card", "happy passover", "seder card", "jewish card", "chag sameach"], ("passover", "card"), "passover.html"),
 "passover_he": _c("Chag Pesach Sameach", "Hebrew  •  21 April 2027", "חג פסח שמח", "Chag Pesach Sameach, Happy Passover",
    "Personalised Hebrew Passover Card with Name, Chag Pesach Sameach Printable Card, Seder Greeting, Instant Print at Home",
    "Deep blue and gold design with matzah.",
    "Passover (Pesach) begins at sunset on Wednesday 21 April 2027.",
    ["passover card", "chag pesach sameach", "hebrew card", "pesach card", "seder card", "jewish card"], ("hebrew passover", "card"), "passover.html"),
 "boishakh_bn": _c("Shubho Noboborsho", "Bengali  •  14 April 2027", "শুভ নববর্ষ", "Shubho Noboborsho, Happy Bengali New Year",
    "Personalised Bengali New Year Card with Name, Shubho Noboborsho Printable Card, Pohela Boishakh Greeting, Print at Home",
    "Red and white Boishakh design with blossoms.",
    "Pohela Boishakh, the Bengali New Year, is on 14 April 2027 in Bangladesh (15 April in West Bengal) - red and white clothes, Mangal Shobhajatra and panta-ilish.",
    ["bengali new year", "pohela boishakh", "shubho noboborsho", "bangla card", "bengali card", "bangladesh gift"], ("noboborsho", "card"), "bengali-new-year.html"),
 "puthandu_ta": _c("Tamil New Year", "Tamil  •  14 April 2027", "இனிய தமிழ்ப் புத்தாண்டு வாழ்த்துக்கள்", "Happy Tamil New Year (Puthandu)",
    "Personalised Tamil New Year Card with Name, Puthandu Vazthukal Printable Card, Tamil Greeting, Sri Lanka, Print at Home",
    "Cream, green and gold design with a festive pot.",
    "Puthandu, the Tamil New Year, is on 14 April 2027 - celebrated in Tamil Nadu, Sri Lanka, Malaysia, Singapore and the Tamil diaspora.",
    ["tamil new year", "puthandu", "tamil card", "sri lanka card", "tamil greeting", "chithirai"], ("tamil new year", "card"), "tamil-new-year.html"),
 "kingsday_nl": _c("Koningsdag", "Dutch  •  27 April 2027", "Fijne Koningsdag!", "Happy King's Day",
    "Personalised King's Day Card with Name, Fijne Koningsdag Printable Card, Dutch Koningsdag Greeting, Orange Card, Print at Home",
    "Bright orange design with golden crowns.",
    "Koningsdag (King's Day), the Netherlands' national birthday party, is on Tuesday 27 April 2027 - everyone in orange, street markets and canal parties.",
    ["kings day", "koningsdag", "dutch card", "netherlands gift", "orange card", "holland card"], ("koningsdag", "card"), "kings-day.html"),
 "navratri_en": _c("Happy Navratri", "Autumn 2027", "Happy Navratri", "",
    "Personalised Navratri Card with Name, Happy Navratri Printable Card, Garba Dandiya Greeting, Durga Puja Card, Print at Home",
    "Magenta and gold design with dandiya sticks.",
    "Navratri, nine nights of garba and dandiya raas, starts around 30 September 2027 and ends with Dussehra.",
    ["navratri card", "happy navratri", "garba card", "dandiya card", "gujarati card", "durga puja"], ("navratri", "card"), "navratri.html"),
 "navratri_gu": _c("Shubh Navratri", "Gujarati  •  Autumn 2027", "શુભ નવરાત્રી", "Shubh Navratri, Happy Navratri",
    "Personalised Gujarati Navratri Card with Name, Shubh Navratri Printable Card, Garba Raas Greeting, Instant Print at Home",
    "Magenta and gold design with dandiya sticks.",
    "Navratri, nine nights of garba and dandiya raas, starts around 30 September 2027.",
    ["navratri card", "gujarati card", "shubh navratri", "garba card", "dandiya card", "gujarati gift"], ("navratri", "card", "gujarati"), "navratri.html"),
 "roshhashanah_en": _c("Shana Tova", "Rosh Hashanah 2027", "Shana Tova", "a good year",
    "Personalised Rosh Hashanah Card with Name, Shana Tova Printable Card, Jewish New Year Greeting, Apples and Honey, Print at Home",
    "Green and gold design with an apple for a sweet new year.",
    "Rosh Hashanah, the Jewish New Year, begins at sunset on 1 October 2027 - apples dipped in honey for a sweet year.",
    ["rosh hashanah card", "shana tova", "jewish new year", "apples and honey", "jewish card", "new year card"], ("rosh hashanah", "card"), "rosh-hashanah.html"),
 "roshhashanah_he": _c("Shana Tova", "Hebrew  •  Rosh Hashanah 2027", "שנה טובה", "Shana Tova, a good year",
    "Personalised Hebrew Rosh Hashanah Card with Name, Shana Tova Printable Card, Jewish New Year Greeting, Print at Home",
    "Green and gold design with an apple for a sweet new year.",
    "Rosh Hashanah, the Jewish New Year, begins at sunset on 1 October 2027.",
    ["rosh hashanah card", "shana tova", "hebrew card", "jewish new year", "jewish card", "apples and honey"], ("hebrew rosh hashanah", "card"), "rosh-hashanah.html"),
 "halloween_en": _c("Happy Halloween", "31 October", "Happy Halloween", "",
    "Personalised Halloween Card with Name, Happy Halloween Printable Card, Kids Halloween Greeting, Pumpkin Card, Print at Home",
    "Midnight purple and orange design with a jack-o'-lantern.",
    "Halloween is on 31 October - costumes, pumpkins and trick-or-treat.",
    ["halloween card", "happy halloween", "pumpkin card", "kids halloween", "spooky card", "trick or treat"], ("halloween", "card"), "halloween.html"),
 "thanksgiving_en": _c("Happy Thanksgiving", "25 November 2027", "Happy Thanksgiving", "",
    "Personalised Thanksgiving Card with Name, Happy Thanksgiving Printable Card, Grateful Greeting, Pumpkin Card, Print at Home",
    "Warm autumn brown and gold design with a pumpkin.",
    "US Thanksgiving is on Thursday 25 November 2027 (Canada: 11 October 2027).",
    ["thanksgiving card", "happy thanksgiving", "grateful card", "fall card", "autumn card", "thankful card"], ("thanksgiving", "card"), "thanksgiving.html"),
 "rakhi_en": _c("Raksha Bandhan", "August 2027", "Happy Raksha Bandhan", "",
    "Personalised Raksha Bandhan Card with Name, Happy Rakhi Printable Card for Brother or Sister, Instant Print at Home",
    "Teal and gold design with a rakhi thread.",
    "Raksha Bandhan (Rakhi), when sisters tie a rakhi on their brothers' wrists, falls in August 2027.",
    ["rakhi card", "raksha bandhan", "card for brother", "card for sister", "indian card", "happy rakhi"], ("raksha bandhan", "card"), "raksha-bandhan.html"),
 "rakhi_hi": _c("Raksha Bandhan", "Hindi  •  August 2027", "रक्षाबंधन की शुभकामनाएं", "Raksha Bandhan ki shubhkamnayein, Happy Raksha Bandhan",
    "Personalised Hindi Raksha Bandhan Card with Name, Rakhi Shubhkamnayein Printable Card for Brother, Print at Home",
    "Teal and gold design with a rakhi thread.",
    "Raksha Bandhan (Rakhi) falls in August 2027.",
    ["rakhi card", "raksha bandhan", "hindi card", "card for brother", "bhai card", "indian card"], ("raksha bandhan", "card", "hindi"), "raksha-bandhan.html"),
 "midautumn_zh": _c("Mid-Autumn Festival", "Chinese  •  15 September 2027", "中秋节快乐", "Zhongqiu jie kuaile, Happy Mid-Autumn Festival",
    "Personalised Mid-Autumn Festival Card with Name, Zhongqiu Jie Kuaile Chinese Printable Card, Mooncake Festival, Print at Home",
    "Midnight blue and gold design with glowing lanterns.",
    "The Mid-Autumn (Mooncake) Festival is on 15 September 2027 - mooncakes, lanterns and the full moon with family.",
    ["mid autumn festival", "mooncake festival", "chinese card", "zhongqiu", "lantern card", "chinese gift"], ("mid-autumn", "card"), "mid-autumn.html"),
 "midautumn_ko": _c("Chuseok", "Korean  •  September 2027", "즐거운 추석 보내세요", "Have a happy Chuseok",
    "Personalised Korean Chuseok Card with Name, Happy Chuseok Printable Card, Korean Thanksgiving Greeting, Print at Home",
    "Midnight blue and gold design with glowing lanterns under the harvest moon.",
    "Chuseok, Korean harvest festival, falls in mid-September 2027 - songpyeon rice cakes and family visits.",
    ["chuseok card", "korean card", "korean thanksgiving", "hangawi", "korean gift", "harvest moon"], ("chuseok", "card"), "mid-autumn.html"),
}
LMETA = {
    "songkran": ("Personalised Songkran Gift Labels with Name, Thai New Year Stickers, Happy Songkran Gift Tags, Printable, Instant Download",
                 ["songkran", "thai new year", "happy songkran", "thai gift tags", "water festival", "songkran stickers"], "Songkran gifts for elders, treats and party favours", "songkran.html"),
    "boishakh": ("Personalised Pohela Boishakh Gift Labels with Name, Shubho Noboborsho Stickers, Bengali New Year Gift Tags, Download",
                 ["pohela boishakh", "bengali new year", "noboborsho", "bangla gift tags", "boishakh", "bengali stickers"], "Boishakh sweets boxes, mishti and gifts", "bengali-new-year.html"),
    "puthandu": ("Personalised Tamil New Year Gift Labels with Name, Puthandu Stickers, Tamil Gift Tags, Printable, Instant Download",
                 ["tamil new year", "puthandu", "tamil gift tags", "sri lanka new year", "avurudu", "tamil stickers"], "Puthandu sweets, payasam jars and gifts", "tamil-new-year.html"),
    "kingsday": ("Personalised King's Day Gift Labels with Name, Koningsdag Stickers, Dutch Orange Party Favour Tags, Instant Download",
                 ["kings day", "koningsdag", "dutch gift tags", "orange party", "holland stickers", "oranje"], "Koningsdag parties, orange treats and favours", "kings-day.html"),
    "midautumn": ("Personalised Mid-Autumn Festival Gift Labels with Name, Mooncake Box Stickers, Chuseok Gift Tags, Download",
                  ["mid autumn festival", "mooncake box", "chuseok", "chinese gift tags", "lantern labels", "zhongqiu"], "mooncake boxes, lantern gifts and Chuseok gift sets", "mid-autumn.html"),
}
CAP = int(sys.argv[sys.argv.index("--cap") + 1]) if "--cap" in sys.argv else 40
ORDER = ["label:songkran", "card:vaisakhi_en", "card:vaisakhi_pa", "card:boishakh_bn", "label:boishakh", "card:puthandu_ta", "label:puthandu",
         "card:passover_en", "card:passover_he", "card:kingsday_nl", "label:kingsday", "card:rakhi_en", "card:rakhi_hi",
         "card:midautumn_zh", "card:midautumn_ko", "label:midautumn", "card:navratri_en", "card:navratri_gu",
         "card:roshhashanah_en", "card:roshhashanah_he", "card:halloween_en", "card:thanksgiving_en"]

# ---------- patch cards.py: new themes + delegate unknown motifs to labels.motif ----------
src = open("gen/cards.py", encoding="utf-8").read()
if '"kingsday"' not in src:
    open("gen/cards.py.bak-festivals3", "w", encoding="utf-8").write(src)
    i = src.index("THEMES = {"); j = src.index("\n}\n", i)
    add = "".join(f'\n    "{k}": dict(bg={v[0]}, fg={v[1]}, acc={v[2]}, line1={v[3]!r}, line2={v[4]!r}, motif="{v[5]}"),' for k, v in CARD_THEMES.items())
    src = src[:j] + add + src[j:]
    k = src.index("\n\ndef motif(")
    src = src[:k] + "\n    else:\n        import labels as _L  # label motifs (wheat, matzah, dandiya, apple, jack, pumpkin, rakhi), 5 Dec 2026\n        _L.motif(d, kind, cx, cy, s, bg, col, acc)" + src[k:]
    open("gen/cards.py", "w", encoding="utf-8").write(src)
    assert '"kingsday"' in src and "_L.motif(d, kind" in src
src = open("gen/cards_lang.py", encoding="utf-8").read()
if "'kingsday', 'nl'" not in src:
    open("gen/cards_lang.py.bak-festivals3", "w", encoding="utf-8").write(src)
    rows = "    # GreetGlobe festivals batch 3, added 5 Dec 2026\n" + "".join(f"    {r!r},\n" for r in ROWS)
    src = src.replace("]\n\n\ndef make(", rows + "]\n\n\ndef make(", 1)
    open("gen/cards_lang.py", "w", encoding="utf-8").write(src)
    assert "'kingsday', 'nl'" in src
src = open("gen/labels.py", encoding="utf-8").read()
if '"kingsday"' not in src:
    open("gen/labels.py.bak-festivals3", "w", encoding="utf-8").write(src)
    i = src.index("THEMES = {"); j = src.index("\n}\n", i)
    src = src[:j] + "".join(f'\n    "{k}": {v!r},' for k, v in LABEL_THEMES.items()) + src[j:]
    open("gen/labels.py", "w", encoding="utf-8").write(src)
    assert '"kingsday"' in src
import cards, cards_lang, labels
from PIL import Image, ImageDraw, ImageFont
ROWMAP = {f"{r[0]}_{r[1]}": r for r in ROWS}
