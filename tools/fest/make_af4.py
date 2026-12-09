"""Builds /srv/etsylister/add_festivals4.py from add_festivals3.py with new data: Urdu Eid + Ramadan cards and
Mother's Day cards in Hindi, Spanish, Arabic, Urdu, Yoruba, Portuguese and Gujarati. 9 Dec 2026."""
src = open('/srv/etsylister/add_festivals3.py', encoding='utf-8').read()
a = src.index('# ===== add_festivals3 data'); b = src.index('# ---------- patch cards.py')
DATA = r'''# ===== add_festivals4 data (9 Dec 2026) =====
CARD_THEMES = {}
ROWS = [  # (theme, lang, line1, line2, script, sample name)
    ("eid", "ur", "عید", "مبارک", "urdu", "Ayesha"),
    ("ramadan", "ur", "رمضان", "مبارک", "urdu", "Bilal"),
    ("mothers", "hi", "मातृ दिवस की", "शुभकामनाएं", "hindi", "Maa"),
    ("mothers", "es", "Feliz Día", "de las Madres", "latin", "Mamá"),
    ("mothers", "ar", "عيد أم", "سعيد", "arabic", "Mama"),
    ("mothers", "ur", "یومِ مادر", "مبارک", "urdu", "Ammi"),
    ("mothers", "yo", "Ìyá mi,", "mo nífẹ̀ẹ́ rẹ", "latinx", "Mama"),
    ("mothers", "pt", "Feliz Dia", "das Mães", "latin", "Mãe"),
    ("mothers", "gu", "માતૃ દિવસની", "શુભેચ્છાઓ", "gujarati", "Ba"),
]
LABEL_THEMES = {}
SAMPLE_EN = {}
LANGNAME = {"en": "", "ur": "Urdu", "hi": "Hindi", "es": "Spanish", "ar": "Arabic", "yo": "Yoruba", "pt": "Portuguese", "gu": "Gujarati"}

def _c(head, sub, greet, meaning, title, design, about, tags, check, page):
    return dict(head=head, sub=sub, greet=greet, meaning=meaning, title=title, design=design, about=about, tags=tags, check=check, page=page)

FREE = "FREE BONUS: every card order gets a free song download from Xmas-world in your inbox. "
MUMABOUT = ("Mother's Day 2027: UK and Nigeria (Mothering Sunday) 7 March; Arab world 21 March; Spain 2 May; "
            "USA, Canada, India, Australia, Brazil, Japan 9 May; Mexico 10 May.")
C = {
 "eid_ur": _c("Eid Mubarak", "Urdu  •  Eid al-Fitr 2027", "عید مبارک", "Eid Mubarak",
    "Personalised Urdu Eid Card with Name, Eid Mubarak Urdu Printable Card, Pakistani Eid Greeting, Eid al-Fitr, Print at Home",
    "Deep green and gold design with a crescent moon.",
    FREE + "Eid al-Fitr is expected around 9-10 March 2027 (depending on the moon sighting).",
    ["eid card", "urdu card", "eid mubarak", "pakistani card", "eid al fitr", "urdu greeting"], ("urdu eid", "card"), "ramadan-eid.html"),
 "ramadan_ur": _c("Ramadan Mubarak", "Urdu  •  Ramadan 2027", "رمضان مبارک", "Ramadan Mubarak",
    "Personalised Urdu Ramadan Card with Name, Ramadan Mubarak Urdu Printable Card, Pakistani Ramadan Greeting, Print at Home",
    "Midnight blue and gold design with a crescent moon.",
    FREE + "Ramadan 2027 is expected to begin around 8 February 2027.",
    ["ramadan card", "urdu card", "ramadan mubarak", "pakistani card", "ramadan kareem", "urdu greeting"], ("urdu ramadan", "card"), "ramadan-eid.html"),
 "mothers_hi": _c("Happy Mother's Day", "Hindi  •  Mother's Day 2027", "मातृ दिवस की शुभकामनाएं", "Matri Diwas ki Shubhkamnayein, Happy Mother's Day",
    "Personalised Hindi Mother's Day Card with Name, Matri Diwas Printable Card for Maa, Indian Mum Card, Print at Home",
    "Soft pink design with hearts.", FREE + MUMABOUT,
    ["mothers day card", "hindi card", "card for maa", "indian mum card", "mothers day india", "hindi greeting"], ("hindi mother", "card"), "mothers-day.html"),
 "mothers_es": _c("Feliz Día de las Madres", "Spanish  •  Mother's Day 2027", "Feliz Día de las Madres", "Happy Mother's Day",
    "Personalised Spanish Mother's Day Card with Name, Feliz Dia de las Madres Printable Card for Mamá, Mexico, Print at Home",
    "Soft pink design with hearts.", FREE + MUMABOUT,
    ["dia de las madres", "spanish card", "card for mama", "mexican card", "mothers day card", "feliz dia mama"], ("spanish mother", "card"), "mothers-day.html"),
 "mothers_ar": _c("Happy Mother's Day", "Arabic  •  21 March 2027", "عيد أم سعيد", "Eid Um Saeed, Happy Mother's Day",
    "Personalised Arabic Mother's Day Card with Name, Eid Um Saeed Printable Card for Mama, 21 March, Print at Home",
    "Soft pink design with hearts.", FREE + MUMABOUT,
    ["mothers day card", "arabic card", "card for mama", "eid al umm", "arabic greeting", "mothers day uae"], ("arabic mother", "card"), "mothers-day.html"),
 "mothers_ur": _c("Happy Mother's Day", "Urdu  •  Mother's Day 2027", "یومِ مادر مبارک", "Yaum-e-Madar Mubarak, Happy Mother's Day",
    "Personalised Urdu Mother's Day Card with Name, Yaum-e-Madar Mubarak Printable Card for Ammi, Pakistani Card, Print at Home",
    "Soft pink design with hearts.", FREE + MUMABOUT,
    ["mothers day card", "urdu card", "card for ammi", "pakistani card", "urdu greeting", "mum card"], ("urdu mother", "card"), "mothers-day.html"),
 "mothers_yo": _c("Ìyá mi", "Yoruba  •  Mother's Day 2027", "Ìyá mi, mo nífẹ̀ẹ́ rẹ", "My mother, I love you",
    "Personalised Yoruba Mother's Day Card with Name, Iya Mi Mo Nife Re Printable Card, Nigerian Mum Card, Print at Home",
    "Soft pink design with hearts.", FREE + MUMABOUT,
    ["mothers day card", "yoruba card", "nigerian card", "card for mama", "naija mum", "mothering sunday"], ("yoruba mother", "card"), "mothers-day.html"),
 "mothers_pt": _c("Feliz Dia das Mães", "Portuguese  •  9 May 2027", "Feliz Dia das Mães", "Happy Mother's Day",
    "Personalised Portuguese Mother's Day Card with Name, Feliz Dia das Maes Printable Card for Mãe, Brazil, Print at Home",
    "Soft pink design with hearts.", FREE + MUMABOUT,
    ["dia das maes", "portuguese card", "brazilian card", "card for mae", "mothers day card", "feliz dia mae"], ("portuguese mother", "card"), "mothers-day.html"),
 "mothers_gu": _c("Happy Mother's Day", "Gujarati  •  Mother's Day 2027", "માતૃ દિવસની શુભેચ્છાઓ", "Matru Divas ni Shubhechhao, Happy Mother's Day",
    "Personalised Gujarati Mother's Day Card with Name, Matru Divas Printable Card for Ba or Mummy, Print at Home",
    "Soft pink design with hearts.", FREE + MUMABOUT,
    ["mothers day card", "gujarati card", "card for ba", "gujarati gift", "indian mum card", "gujarati greeting"], ("gujarati mother", "card"), "mothers-day.html"),
}
LMETA = {}
CAP = int(sys.argv[sys.argv.index("--cap") + 1]) if "--cap" in sys.argv else 40
ORDER = ["card:" + k for k in C]

'''
out = src[:a] + DATA + src[b:]
out = out.replace("\"'kingsday', 'nl'\" not in src", "\"'mothers', 'gu'\" not in src").replace("assert \"'kingsday', 'nl'\" in src", "assert \"'mothers', 'gu'\" in src")
out = out.replace("festivals3_contact", "festivals4_contact").replace("festivals3_result", "festivals4_result").replace("bak-festivals3", "bak-festivals4")
out = out.replace("GreetGlobe festivals batch 3, added 5 Dec 2026", "Urdu Eid/Ramadan + Mother's Day languages, added 9 Dec 2026")
open('/srv/etsylister/add_festivals4.py', 'w', encoding='utf-8').write(out)
print('ok', len(out))
