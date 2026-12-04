#!/usr/bin/env python3
"""Builds festival pages in the same layout as hanukkah.html and adds them to the festivals.html hub and sitemap.
Respectful content only: no religious figures as jokes, no stereotypes. Added 4 Dec 2026 (Three Kings Day,
Orthodox Christmas, Orthodox Easter, Sallah, Nigerian Independence Day, New Yam Festival, Osun-Osogbo,
Calabar Carnival, Dia de los Muertos). Run from the repo root: python3 tools/festival_pages.py"""
import html, json, re, os

SHOP = "https://xmasworlduk.etsy.com"  # swap for shop.html?f=<filter> once the shop page has festival filters
AMZ = "https://www.amazon.co.uk/s?k={}&tag=xmasworld04-21"
E = html.escape

F = [
  dict(slug="three-kings-day", name="Three Kings Day", emoji="👑", col="#5a2a82", date="6 January 2027", iso="2027-01-06",
       faith="Christian – Spain and Latin America", short="Three Kings Day (Día de Reyes)",
       what="Three Kings Day, or Día de Reyes, marks Epiphany: the day the three wise men, guided by a star, arrived with gifts for the baby Jesus. In Spain and much of Latin America it is the main gift-giving day of the Christmas season.",
       how="On the evening of 5 January towns hold a Cabalgata de Reyes, a parade where the kings throw sweets to the crowds. Children leave their shoes out, often with water or grass for the camels, and wake to presents. Families share a roscón (or rosca) de reyes, a ring-shaped sweet bread with a small figure hidden inside; in Mexico whoever finds it hosts a tamales party on 2 February.",
       world=[("Madrid", "The Cabalgata de Reyes parade through the city centre on 5 January.", "Madrid Cabalgata de Reyes"),
              ("Mexico City", "Giant roscas shared in the Zócalo and family rosca nights.", "Mexico City rosca de reyes Zocalo"),
              ("Puerto Rico", "Children fill shoeboxes with grass for the kings' camels.", "Puerto Rico Dia de Reyes tradition"),
              ("Seville", "One of Spain's oldest and biggest kings' parades.", "Sevilla Cabalgata de Reyes")],
       greet=["¡Felices Reyes! (Happy Kings' Day!)", "¡Feliz Día de Reyes!", "Que los Reyes Magos te traigan mucha alegría. (May the Three Kings bring you lots of joy.)"],
       gifts=[("https://www.etsy.com/listing/4631904376", "💌 ¡Felices Reyes! card with their name (Spanish, printable) →"),
              ("https://www.etsy.com/listing/4631897497", "🏷️ Three Kings Day gift labels with their name →"),
              (SHOP, "✨ More personalised gifts from our Etsy shop →"),
              (AMZ.format("roscon+de+reyes+mould"), "Roscón de reyes baking →"),
              (AMZ.format("spanish+childrens+books"), "Spanish children's books →")]),
  dict(slug="orthodox-christmas", name="Orthodox Christmas", emoji="⭐", col="#12306a", date="7 January 2027", iso="2027-01-07",
       faith="Orthodox Christian", short="Orthodox Christmas",
       what="Many Orthodox churches keep the older Julian calendar, so their Christmas falls on 7 January. It is celebrated by Russian, Serbian, Georgian, Ethiopian (Genna), Eritrean and Coptic Christians and many others. Greek and Cypriot churches, and since 2023 many Ukrainian families, celebrate on 25 December.",
       how="Christmas Eve often ends a period of fasting with a meatless supper once the first star appears. Russian and Ukrainian families serve kutia, a wheat and honey dish, at a meal of twelve dishes. Serbian families burn a badnjak oak branch and bake česnica bread with a coin hidden inside. In Ethiopia people dress in white for all-night church services and share doro wat. Coptic Christians attend a midnight liturgy, and Greek children sing kalanda carols from door to door.",
       world=[("Moscow", "The Christmas Eve liturgy at the Cathedral of Christ the Saviour.", "Moscow Orthodox Christmas liturgy Christ the Saviour"),
              ("Belgrade", "Badnjak bonfires lit outside churches on Christmas Eve.", "Belgrade badnjak Christmas Eve"),
              ("Lalibela, Ethiopia", "Pilgrims in white gather at the rock-hewn churches for Genna.", "Lalibela Genna Ethiopian Christmas"),
              ("Cairo", "Coptic midnight Christmas liturgy.", "Coptic Christmas midnight mass Cairo")],
       greet=["С Рождеством Христовым! (Russian: S Rozhdestvom Khristovym)", "Христос се роди! (Serbian: Hristos se rodi – Christ is born)",
              "Срећан Божић! (Serbian: Srećan Božić)", "Христос народився! (Ukrainian: Khrystos narodyvsia)",
              "З Різдвом Христовим! (Ukrainian: Z Rizdvom Khrystovym)", "መልካም ገና! (Amharic: Melkam Genna)",
              "Καλά Χριστούγεννα! (Greek: Kala Christougenna)", "عيد ميلاد مجيد (Arabic, Coptic families: Eid milad majid)"],
       gifts=[("https://www.etsy.com/listing/4631904408", "💌 Russian Christmas card with their name →"),
              ("https://www.etsy.com/listing/4631897373", "💌 Serbian Christmas card with their name →"),
              ("https://www.etsy.com/listing/4631904468", "💌 Ukrainian Christmas card with their name →"),
              ("https://www.etsy.com/listing/4631897401", "💌 Amharic Christmas card (መልካም ገና) with their name →"),
              ("https://www.etsy.com/listing/4631897437", "💌 Greek Christmas card with their name →"),
              ("https://www.etsy.com/listing/4631904616", "🏷️ Orthodox Christmas gift labels with their name →"),
              (SHOP, "✨ More personalised gifts from our Etsy shop →")]),
  dict(slug="orthodox-easter", name="Orthodox Easter", emoji="🥚", col="#9a1b1b", date="2 May 2027", iso="2027-05-02",
       faith="Orthodox Christian", short="Orthodox Easter (Pascha)",
       what="Pascha, Orthodox Easter, is the most important day of the Orthodox year, celebrating the resurrection of Christ. Its date follows the Julian calendar, so it often falls later than Western Easter: in 2027 it is on 2 May, five weeks after Western Easter.",
       how="After the long Lenten fast, churches hold a midnight service where candles are lit from one flame and passed through the crowd. Eggs are dyed deep red and cracked against each other in a friendly contest. Families bake kulich and paskha (Russia), tsoureki (Greece) and pogača (Serbia), and gather for a feast, often with roast lamb. In Ethiopia, Fasika ends a 55-day fast.",
       world=[("Athens", "Candles lit from the Holy Light at midnight across the city.", "Athens Orthodox Easter midnight candles"),
              ("Corfu", "Pots smashed from balconies on Holy Saturday morning.", "Corfu Easter pot throwing"),
              ("Moscow", "Kulich and eggs blessed in churchyards.", "Moscow Easter kulich blessing"),
              ("Addis Ababa", "Fasika celebrations after the all-night service.", "Ethiopian Fasika Easter Addis Ababa")],
       greet=["Христос воскресе! (Russian/Serbian: Christ is risen) – Воистину воскресе!", "Χριστός Ανέστη! (Greek: Christos Anesti) – Αληθώς Ανέστη!",
              "Христос воскрес! (Ukrainian: Khrystos voskres)", "Hristos a înviat! (Romanian)", "መልካም ፋሲካ! (Amharic: Melkam Fasika)"],
       gifts=[("https://www.etsy.com/listing/4631879425", "🏷️ Easter gift labels with their name →"),
              (SHOP, "✨ Personalised gifts from our Etsy shop →"),
              (AMZ.format("egg+dye+red+easter"), "Red egg dye →"), (AMZ.format("tsoureki"), "Tsoureki and Easter breads →")]),
  dict(slug="sallah", name="Sallah", emoji="🌙", col="#14614a", date="Small Sallah about 9 March 2027 · Big Sallah about 16 May 2027", iso="2027-03-09",
       faith="Muslim – Nigeria and West Africa", short="Sallah (Eid in Nigeria)",
       what="In Nigeria, the two Eids are known as Sallah. Small Sallah is Eid al-Fitr, at the end of Ramadan; Big Sallah (Babbar Sallah, or Ileya in Yoruba) is Eid al-Adha. Both are public holidays and times for prayer, family and generosity.",
       how="Families attend Eid prayers in their best new clothes, visit relatives and share food with neighbours and those in need. In northern cities such as Kano, Katsina, Zaria and Bida, the Durbar festival follows: hundreds of horsemen in brilliant robes and turbans ride in procession to salute the Emir, with drummers and trumpeters (Hawan Sallah).",
       world=[("Kano", "The Durbar horse procession to the Emir's palace.", "Kano Durbar festival Sallah"),
              ("Katsina", "Colourful Hawan Sallah rides through the old city.", "Katsina Durbar Sallah"),
              ("Lagos", "Eid prayers and Ileya family feasts.", "Lagos Ileya Eid celebration"),
              ("Bida", "The Nupe Durbar with its royal horsemen.", "Bida Durbar festival")],
       greet=["Barka da Sallah! (Hausa: Happy Sallah)", "Barka da Sallah, Allah ya maimaita mana! (Hausa: may God let us see many more)",
              "Ẹ kú ọdún Ileya! (Yoruba, for Big Sallah)", "Eid Mubarak!"],
       gifts=[("https://www.etsy.com/listing/4631693627", "🏷️ Eid Mubarak gift labels with their name →"),
              (SHOP, "✨ Personalised Eid cards and gifts from our Etsy shop →"),
              (AMZ.format("eid+gift+box"), "Eid gift boxes →"), (AMZ.format("eid+decorations"), "Eid decorations →")],
       note="Islamic festival dates depend on the sighting of the moon and may move by a day."),
  dict(slug="nigeria-independence-day", name="Nigerian Independence Day", emoji="🇳🇬", col="#0b7a3b", date="1 October 2027", iso="2027-10-01",
       faith="National – Nigeria", short="Nigerian Independence Day",
       what="On 1 October 1960 Nigeria became independent from Britain. In 2027 the country marks 67 years of independence, celebrated at home and by the Nigerian diaspora around the world.",
       how="Green-white-green flags fly everywhere. There are parades and a flag ceremony at Eagle Square in Abuja, school march-pasts, concerts and big family gatherings with jollof rice, suya and small chops. Communities abroad, from London to Houston, hold their own parades and parties.",
       world=[("Abuja", "The national parade at Eagle Square.", "Nigeria Independence Day Eagle Square parade"),
              ("Lagos", "Concerts and celebrations across the city.", "Lagos Independence Day celebration"),
              ("London", "Nigerian community parades and parties.", "London Nigeria Independence Day celebration"),
              ("Houston", "Nigerian Independence Day festival.", "Houston Nigerian independence festival")],
       greet=["Happy Independence Day, Nigeria! 🇳🇬", "Ẹ kú ayẹyẹ ọjọ́ òmìnira! (Yoruba)", "Ezigbo ụbọchị nnwere onwe! (Igbo)",
              "Barka da ranar 'yancin kai! (Hausa)"],
       gifts=[(SHOP, "✨ Yoruba, Igbo and Hausa cards and gifts from our Etsy shop →"),
              (AMZ.format("nigeria+flag"), "Nigerian flags and bunting →"), (AMZ.format("nigerian+cookbook"), "Nigerian cookbooks →")]),
  dict(slug="new-yam-festival", name="New Yam Festival", emoji="🍠", col="#8a5a00", date="August 2027 (dates vary by community)", iso="2027-08-15",
       faith="Igbo – south-east Nigeria and the diaspora", short="Igbo New Yam Festival (Iri Ji)",
       what="Iri Ji, the New Yam Festival, is the Igbo thanksgiving for the yam harvest. Yam is the king of crops in Igboland, and the festival marks the end of one farming season and the start of the next. Each community sets its own date, usually between August and October.",
       how="No new yam is eaten until the festival begins. The traditional ruler or the eldest man offers thanks and eats the first yam. Then come masquerades, dancing, wrestling, music and feasts of roasted yam with palm oil, pounded yam and yam pepper soup. Igbo communities abroad hold their own Iri Ji celebrations.",
       world=[("Enugu", "Traditional rulers lead the first yam ceremony.", "Iri Ji new yam festival Enugu"),
              ("Mbaise, Imo State", "Masquerades and dances at the Iwa Ji.", "Mbaise new yam festival"),
              ("London", "The Igbo community's Iri Ji celebration.", "London Iri Ji new yam festival"),
              ("Aguleri", "Celebrations in one of the oldest Igbo towns.", "Aguleri new yam festival")],
       greet=["Happy New Yam Festival!", "Ezigbo Iri Ji! (Igbo: Happy New Yam Festival)", "Ẹ kú ọdún ìṣu tuntun! (Yoruba)"],
       gifts=[(SHOP, "✨ Igbo cards and personalised gifts from our Etsy shop →"),
              (AMZ.format("igbo+language+book"), "Igbo language books →"), (AMZ.format("african+print+fabric"), "African print fabrics →")]),
  dict(slug="osun-osogbo", name="Osun-Osogbo Festival", emoji="🌊", col="#1f6f8b", date="August 2027 (date set each year in Osogbo)", iso="2027-08-14",
       faith="Yoruba – Osogbo, Osun State", short="Osun-Osogbo Festival",
       what="The Osun-Osogbo Festival honours Ọ̀ṣun, the Yoruba orisha of the river, fertility and love, at the Osun Sacred Grove in Osogbo, a UNESCO World Heritage Site. It brings together worshippers, families and visitors from across Nigeria and the Yoruba diaspora in Brazil, Cuba and the US.",
       how="The festival runs for about two weeks of ceremonies, music and drumming. On the final day the Ataoja of Osogbo and the Arugba, a young woman chosen to carry a sacred calabash of offerings, lead a great procession to the river, where people pray for blessings. Visitors are asked to respect the grove and the rituals.",
       world=[("Osogbo", "The grand procession to the Osun river.", "Osun Osogbo festival grand finale Arugba"),
              ("The Sacred Grove", "Shrines and sculptures in the UNESCO forest.", "Osun Osogbo Sacred Grove"),
              ("Salvador, Brazil", "Oxum is honoured in Afro-Brazilian tradition.", "Salvador Bahia Oxum celebration")],
       greet=["Ore Yeye o! (Yoruba praise for Ọ̀ṣun)", "Ẹ kú ọdún Ọ̀ṣun! (Yoruba: Happy Osun festival)", "Happy Osun-Osogbo Festival!"],
       gifts=[(SHOP, "✨ Yoruba cards and personalised gifts from our Etsy shop →"),
              (AMZ.format("yoruba+language+book"), "Yoruba language books →"), (AMZ.format("adire+fabric"), "Adire fabrics →")]),
  dict(slug="calabar-carnival", name="Calabar Carnival", emoji="🎭", col="#c2185b", date="December 2026 · grand street parade around 27–28 December", iso="2026-12-27",
       faith="Cross River State, Nigeria", short="Carnival Calabar",
       what="Carnival Calabar, often called Africa's biggest street party, fills the city of Calabar in Cross River State throughout December as part of its Christmas festival. It was founded in 2004 and now draws visitors from across Nigeria and the world.",
       how="The highlight is the grand parade, when carnival bands such as Seagull, Bayside, Passion 4, Masta Blasta and Freedom dance through the streets in spectacular costumes on a route of about 12 km, competing for the top prize. There is also a children's carnival, a bikers' parade, concerts and plenty of Efik and Ibibio food such as afang and edikang ikong soup.",
       world=[("Calabar", "The grand parade of carnival bands.", "Carnival Calabar grand parade"),
              ("Calabar", "The children's carnival.", "Calabar children's carnival"),
              ("Calabar", "The bikers' carnival.", "Calabar bikers carnival")],
       greet=["Happy Carnival Calabar! 🎭", "Carnival don land o! (Pidgin)", "Ezigbo Ekeresimesi! (Igbo: Merry Christmas)",
              "Barka da Kirsimeti! (Hausa: Merry Christmas)", "Ẹ kú ọdún o! (Yoruba: season's greetings)"],
       gifts=[(SHOP, "✨ Nigerian Christmas cards in Yoruba, Igbo, Hausa and Pidgin from our Etsy shop →"),
              (AMZ.format("carnival+costume+accessories"), "Carnival accessories →"), (AMZ.format("african+print+fabric"), "African print fabrics →")]),
  dict(slug="dia-de-los-muertos", name="Día de los Muertos", emoji="🌼", col="#d9730d", date="1–2 November 2027", iso="2027-11-01",
       faith="Mexico and Mexican communities", short="Día de los Muertos (Day of the Dead)",
       what="Día de los Muertos is a Mexican tradition, recognised by UNESCO, in which families lovingly remember relatives who have died and welcome their spirits home for a night. It is a warm, colourful celebration of memory and family, and quite different from Halloween.",
       how="Families build ofrendas, home altars decorated with photos of loved ones, candles, their favourite foods and pan de muerto bread. Bright orange cempasúchil marigolds, whose colour and scent are said to guide the spirits, and cut-paper papel picado banners fill homes and streets. Families visit cemeteries to clean and decorate graves and share music and stories.",
       world=[("Mexico City", "The great parade and ofrendas in the Zócalo.", "Mexico City Dia de Muertos parade ofrendas"),
              ("Pátzcuaro, Michoacán", "Candlelit vigils on Janitzio island.", "Patzcuaro Janitzio Dia de Muertos"),
              ("Oaxaca", "Marigold-filled cemeteries and markets.", "Oaxaca Dia de Muertos marigolds"),
              ("Los Angeles", "Ofrendas at Olvera Street and Hollywood Forever.", "Los Angeles Dia de los Muertos Olvera Street")],
       greet=["¡Feliz Día de Muertos!", "Recordamos con amor a quienes ya no están. (We lovingly remember those who are no longer with us.)",
              "Que su luz nos acompañe siempre. (May their light always be with us.)"],
       gifts=[(SHOP, "✨ Personalised gifts from our Etsy shop →"),
              (AMZ.format("papel+picado"), "Papel picado banners →"), (AMZ.format("marigold+garland"), "Marigold garlands →"),
              (AMZ.format("ofrenda+candles"), "Candles for an ofrenda →")]),
]


def page(f, foot):
    t = f"{f['name']} {f['iso'][:4]}: date, traditions and greetings – Xmas-world.com"
    desc = f"{f['short']} ({f['date']}): what it is, how it is celebrated around the world, greetings to share and gift ideas."
    url = f"https://www.xmas-world.com/{f['slug']}.html"
    ld = {"@context": "https://schema.org", "@type": "Event", "name": f["short"], "startDate": f["iso"],
          "eventAttendanceMode": "https://schema.org/MixedEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled",
          "location": {"@type": "VirtualLocation", "url": url}, "description": f["what"],
          "organizer": {"@type": "Organization", "name": "Xmas-world.com", "url": "https://www.xmas-world.com/"}}
    world = "\n".join(f'<div class="card"><h3>{E(c)}</h3><p>{E(p)}</p><div class="links"><a href="https://www.youtube.com/results?search_query={q.replace(" ", "+")}" target="_blank" rel="noopener">▶ Watch</a></div></div>' for c, p, q in f["world"])
    greets = "\n".join(f'<button class="greet" data-g="{E(g)}">{E(g)} <span>Share</span></button>' for g in f["greet"])
    gifts = "\n".join(f'<li><a href="{E(u)}" target="_blank" rel="noopener{" sponsored" if "amazon." in u else ""}">{E(l)}</a></li>' for u, l in f["gifts"])
    note = f'\n<p class="disc">{E(f["note"])}</p>' if f.get("note") else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="{f['col']}">
<title>{E(t)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>{f['emoji']}</text></svg>">
<link rel="stylesheet" href="style.css?v=6">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Xmas-world.com">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{E(t)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="https://amp-acc-f3a9e2da18fe-xmasworld-music-d558b1c9.cdn.ample.computer/og/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body data-nosnow="1">
<header class="subhead fest" style="--fh:{f['col']}">
<a class="logo" href="index.html">🎄 Xmas-world.com</a>
<p>Festivals around the world</p>
</header>
<nav id="sitenav">
<a class="navlogo" href="index.html">🎄 Xmas-world.com</a>
<a href="index.html">🏠 Home</a>
<a href="shop.html">🛍️ Shop</a>
<a href="gifts.html">🎁 Gifts</a>
<a href="fireworks.html">🎆 Fireworks</a>
<a href="music.html">🎶 Music</a>
<a href="comedy.html">😂 Comedy</a>
<a href="world.html">🌍 Around the World</a>
<a href="festivals.html">🪔 World Festivals</a>
</nav>
<section class="festhero" style="--fh:{f['col']}">
<div class="fe" aria-hidden="true">{f['emoji']}</div>
<h1 class="pt">{E(f['name'])}</h1>
<p class="fdate">{E(f['date'])}</p>
<p class="ffaith">{E(f['faith'])}</p>
<div id="fcount" data-date="{f['iso']}"></div>
</section>
<section>
<div class="seo-text">
<h2>What is {E(f['name'])}?</h2>
<p>{E(f['what'])}</p>
<h2>How it's celebrated</h2>
<p>{E(f['how'])}</p>
</div>
</section>
<section>
<h2>🌍 {E(f['name'])} around the world</h2>
<div class="grid">
{world}
</div>
</section>
<section>
<h2>💬 Send a greeting</h2>
<div class="greets">
{greets}
</div>
</section>
<section>
<h2>🎁 Gift ideas</h2>
<div class="card"><ul class="gl">
{gifts}
</ul></div>
<p class="disc">Affiliate links: we may earn a small commission at no extra cost to you.</p>{note}
<p class="soon" style="margin-top:20px"><a href="festivals.html">← All world festivals</a></p>
</section>
{foot}"""


if __name__ == "__main__":
    src = open("hanukkah.html", encoding="utf-8").read()
    foot = src[src.index("<footer>"):]
    hub = open("festivals.html", encoding="utf-8").read()
    sm = open("sitemap.xml", encoding="utf-8").read()
    for f in F:
        open(f"{f['slug']}.html", "w", encoding="utf-8").write(page(f, foot))
        if f'href="{f["slug"]}.html"' not in hub:
            tile = (f'<a class="tile ftile" href="{f["slug"]}.html" data-date="{f["iso"]}" style="--fh:{f["col"]}"><span>{f["emoji"]}</span>'
                    f'{E(f["name"])}<small>{E(f["date"])}</small><small class="ff">{E(f["faith"])}</small></a>\n')
            i = hub.index('<div class="tiles fests"'); j = hub.index("</div>", i)
            hub = hub[:j] + tile + hub[j:]
        loc = f"https://www.xmas-world.com/{f['slug']}.html"
        if loc not in sm:
            sm = sm.replace("</urlset>", f"<url><loc>{loc}</loc><lastmod>2026-12-04</lastmod></url>\n</urlset>")
    names = "Three Kings Day, Orthodox Christmas, Hanukkah, Lunar New Year, Valentine&#x27;s, Ramadan and Eid, Sallah, Holi, Easter, Orthodox Easter, Vaisakhi, Passover, Osun-Osogbo, Navratri, Nigerian Independence Day, Diwali, Día de los Muertos, Calabar Carnival and more"
    hub = re.sub(r'(<meta (?:name="description"|property="og:description") content=")Every major festival in one place: [^"]*?, with dates',
                 lambda m: m.group(1) + f"Every major festival in one place: {names}, with dates", hub)
    open("festivals.html", "w", encoding="utf-8").write(hub)
    open("sitemap.xml", "w", encoding="utf-8").write(sm)
    print("built", len(F), "pages")
