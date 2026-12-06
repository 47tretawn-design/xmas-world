"""Builds the Xmas-world master list (.xlsx) from live data. Run on the etsylister server with venv python."""
import sys, json, requests
sys.path.insert(0, '/srv/etsylister'); import app
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
CDN = 'https://amp-acc-f3a9e2da18fe-xmas-world-social-f7043d43.cdn.ample.computer/'
DESC = {
"0719": "Night car outside hotel with Christmas lights",
"0720": "Hotel lobby, Christmas trees and staircase",
"0844": "Busker with accordion (tube)",
"0845": "Regent St / West End street",
"0847": "Garlanded Mayfair doorway",
"0848": "Supercars on Mayfair street",
"0849": "Bond St shopfronts",
"0851": "Luxury store interior with chandeliers",
"0852": "Restaurant interior, festive",
"0857": "Photo: luxury car rear, number plate",
"0858": "Bond St with lights and shoppers",
"0859": "Bond St shopfronts",
"0861": "West End street",
"0863": "Bond St shoppers",
"0864": "Mayfair street",
"0865": "Store window display",
"0866": "Store window display (green)",
"0869": "Christmas window",
"0870": "Very short clip",
"0871": "Shoppers with bags",
"0873": "Jewellery store front with garlands",
"0875": "West End street",
"0876": "Shoppers on Bond St",
"0877": "Bond St",
"0878": "Christmas window",
"0879": "Arcade with lights",
"0880": "Rickshaw on street",
"0882": "Regent St",
"0884": "Shop window / street",
"0885": "Classic car in showroom",
"0886": "Car showroom",
"0887": "Store with Christmas tree",
"0890": "Food hall Christmas displays (long)",
"0891": "Burlington Arcade entrance, glowing",
"0892": "Starlit arcade with paper stars (long)",
"0893": "Street with phone box",
"0894": "Regent St parade (720p, long)",
"0895": "Regent St parade (720p, long)",
"0896": "Regent St parade (720p, long)",
"0897": "Department store interior crowds (long)",
"0898": "Store interior, chandelier",
"0900": "Christmas balloons display",
"0901": "Regent St",
"0902": "Regent St angels",
"0903": "Photo: Piccadilly street sign",
"0905": "Photo: shoe shine stall",
"0906": "Photo: shop display",
"0907": "Photo: panther statue",
"0908": "Photo: sculpture",
"0911": "Short clip",
"0912": "Regent St parade",
"0913": "Regent St parade, marching band",
"0914": "Regent St angels and dome",
"0915": "Regent St angels",
"0916": "Regent St buildings",
"0917": "Oxford St festive store front",
"0918": "Regent St curve, evening",
"0919": "Regent St evening",
"0920": "Photo: REGENT STREET barrier sign",
"0921": "Regent St parade with buses and lights",
"0922": "Regent St",
"0923": "Regent St angels close",
"0924": "Red bus / Oxford Circus",
"0925": "Oxford St lights canopy",
"0926": "Regent St",
"0927": "Giant decorated Christmas tree (long)",
"0928": "Oxford St evening crowds",
"0929": "Regent St angels (long)",
"0930": "Oxford St tree at dusk",
"0932": "Short clip",
"0933": "Photo: street at night",
"0934": "Market stalls evening",
"0935": "Shop staff and red flowers",
"0936": "Regent St",
"0937": "Regent St",
"0938": "Neon store window",
"0939": "Store windows with wreaths",
"0940": "Window display",
"0941": "Window display (Santa)",
"0942": "Short clip",
"0943": "Photo: Selfridges plaque",
"0945": "Neon city window",
"0946": "Neon window display",
"0948": "Fireworks window display",
"0949": "Window",
"0950": "Oxford St",
"0951": "Red Christmas tree sculpture",
"0952": "Store interior display",
"0953": "Red tree sculpture close",
"0954": "Food counter",
"0955": "Cafe counter",
"0956": "Oxford St",
"0957": "Oxford St (long)",
"0959": "Pop-up shop",
"0960": "Very short clip",
"0961": "Photo: Hello lip balm display",
"0962": "Photo: product close-up",
"0964": "Photo: M&S Foodhall at night",
"0965": "Photo: night street, red bus",
"0966": "Pink-lit building at night",
"0967": "Victorian building lit gold at night",
"0968": "Night pavement",
"0969": "Night street",
"0970": "Photo: The Food Hall at night",
"0972": "Photo: pink-lit store at night",
"0973": "Screenshot",
"0973_2": "Screenshot",
"0975": "Screenshot",
"0975_2": "Screenshot",
"0977": "Screenshot: Trafalgar carols info"
}
USED = {
"0923": "Merch batch 1 (poster, card, ornament, mug), wallpaper pack",
"0916": "Merch batch 1 mug",
"0847": "Merch batch 1 mug",
"0965": "Merch batch 2 poster + mug, wallpaper pack",
"0892": "Merch batch 2 ornament + mug, wallpaper pack",
"0967": "Merch batch 2 ornament + mug, wallpaper pack",
"0920": "Wallpaper pack",
"0927": "Wallpaper pack",
"0914": "Wallpaper pack",
"0925": "Wallpaper pack",
"0918": "Wallpaper pack",
"0894": "Regent St parade video",
"0895": "Regent St parade video",
"0896": "Regent St parade video",
"0912": "Regent St parade video",
"0913": "Regent St parade video",
"0921": "Regent St parade video"
}
TRACKS = [["Xmas Hits", "80s Christmas Chart-Topper", "001.mp3"], ["Xmas Hits", "Christmas Dance Around the World", "002.mp3"], ["Xmas Hits", "Unforgettable Christmas", "004.mp3"], ["Xmas Hits", "Bollywood Afro-House Christmas", "008.mp3"], ["Xmas Hits", "Christmas (Dance Mix)", "010.mp3"], ["Xmas Hits", "UK Jungle Christmas Anthem", "011.mp3"], ["Xmas Hits", "80s Charity Christmas Anthem", "015.mp3"], ["Xmas Hits", "Christmas Pop Anthem", "019.mp3"], ["Xmas Hits", "Bollywood Christmas Dance", "021.mp3"], ["Xmas Hits", "Christmas (Club Mix)", "022.mp3"], ["Xmas Hits", "Bollywood Christmas Pop", "023.mp3"], ["Xmas Hits", "Magical Christmas Pop", "026.mp3"], ["Xmas Hits", "Bollywood House Christmas", "027.mp3"], ["Xmas Hits", "Gujarati Garba Christmas", "028.mp3"], ["Xmas Hits", "Euphoric Christmas Dance Anthem", "029.mp3"], ["Xmas Hits", "Christmas 2026 Party", "038.mp3"], ["Xmas Hits", "Christmas Around the World", "039.mp3"], ["Xmas Hits", "Christmas Bells Carol", "040.mp3"], ["Xmas Hits", "Christmas Glow", "041.mp3"], ["Xmas Hits", "Christmas Glow (Alt Mix)", "042.mp3"], ["Ibiza Anthems for Xmas", "Afro-Latin House", "003.mp3"], ["Ibiza Anthems for Xmas", "Melodic Afro-House", "007.mp3"], ["Ibiza Anthems for Xmas", "Smooth Afro-Latin Nights", "013.mp3"], ["Ibiza Anthems for Xmas", "Ibiza Midnight Trance", "014.mp3"], ["Ibiza Anthems for Xmas", "Afro-Arabic Latin House", "018.mp3"], ["Ibiza Anthems for Xmas", "Latin Afro-House Nights I", "020.mp3"], ["Ibiza Anthems for Xmas", "Latin Tech House", "025.mp3"], ["Ibiza Anthems for Xmas", "Latin Afro-House Nights II", "031.mp3"], ["Ibiza Anthems for Xmas", "Ibiza Sunset", "032.mp3"], ["Ibiza Anthems for Xmas", "Latin Afro-House Nights III", "034.mp3"], ["Ibiza Anthems for Xmas", "Latin Afro-House Nights IV", "037.mp3"], ["Non-Xmas Hits", "International Dance Anthem", "005.mp3"], ["Non-Xmas Hits", "Feel-Good Reggae-Pop", "006.mp3"], ["Non-Xmas Hits", "Bhangra Latin Fusion", "016.mp3"], ["Non-Xmas Hits", "Poker Night Country", "017.mp3"], ["Non-Xmas Hits", "Bollywood Love Song", "024.mp3"], ["Non-Xmas Hits", "90s Ragga Jungle", "030.mp3"], ["Non-Xmas Hits", "Stadium Rock Anthem", "033.mp3"], ["Non-Xmas Hits", "Romantic Dance-Pop", "035.mp3"], ["Non-Xmas Hits", "60s Bollywood Ballad", "036.mp3"], ["Party Around the World", "Island Drums Riddim", "043.mp3"], ["Party Around the World", "Jamaica Bassline", "044.mp3"], ["Party Around the World", "World Drums Party", "045.mp3"], ["Party Around the World", "Global Beat", "046.mp3"], ["Party Around the World", "Fiesta Latina", "047.mp3"], ["Party Around the World", "Ibiza Sunrise", "048.mp3"], ["Party Around the World", "Ibiza Nights", "049.mp3"], ["Party Around the World", "Detty December Christmas (NEW)", "050.mp3"], ["Party Around the World", "Bandra Wali Christmas (NEW)", "051.mp3"], ["Party Around the World", "Patel Bolo Christmas (Jalsa Karo) (NEW)", "052.mp3"]]
wb = Workbook()
def sheet(ws, head, rows, widths):
    ws.append(head)
    for c in ws[1]: c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='B21826')
    for r in rows: ws.append(r)
    for i, w in enumerate(widths): ws.column_dimensions[chr(65 + i)].width = w
    ws.freeze_panes = 'A2'
# Etsy listings
d = app.load(); shop = d['shop_id']; L = []; off = 0
while True:
    r = app.call(d, 'GET', f'/shops/{shop}/listings', params={'state': 'active', 'limit': 100, 'offset': off}).json()
    res = r.get('results', []); L += res; off += len(res)
    if not res or off >= r.get('count', 0): break
def kind(t):
    t = t.lower()
    for k, v in [('wallpaper', 'Phone wallpaper (digital)'), ('mug', 'Mug'), ('ornament', 'Ornament'), ('print', 'Print'), ('poster', 'Print'), ('sweatshirt', 'Sweatshirt'), ('hoodie', 'Hoodie'),
                 ('t-shirt', 'T-shirt'), ('tote', 'Tote bag'), ('sticker', 'Sticker'), ('case', 'Phone case'), ('label', 'Labels (digital)'), ('song', 'Name song (digital)'),
                 ('santa video', 'Santa video (digital)'), ('letter', 'Santa letter (digital)'), ('bodysuit', 'Baby bodysuit'), ('card', 'Card')]:
        if k in t: return v
    return 'Other'
merch = d.get('merch', {})
rows = []
for x in L:
    p = x['price']['amount'] / x['price']['divisor']; lid = str(x['listing_id'])
    rows.append([kind(x['title']), x['title'], p, x.get('type', ''), 'Printful' if lid in merch else ('Digital, auto-delivered' if x.get('type') == 'download' else ''),
                 x.get('views') or 0, x.get('num_favorers') or 0, f"https://www.etsy.com/listing/{lid}"])
rows.sort(key=lambda r: (r[0], r[1]))
sheet(wb.active, ['Product type', 'Title', 'Price GBP', 'Physical / download', 'Fulfilment', 'Views', 'Favourites', 'Link'], rows, [24, 80, 10, 18, 22, 8, 10, 46])
wb.active.title = 'Etsy listings'
# Footage
F = requests.get(CDN + 'inventory/footage.json', timeout=30).json()
rows = []
for k in sorted(F):
    v = F[k]; base = k.split('_')[0]
    rows.append(['IMG_' + k, v['type'], v['seconds'], v['res'], DESC.get(k, DESC.get(base, '')), USED.get(base, ''), 'xmas-world-raw bucket: ldn_raw/20261205/'])
sheet(wb.create_sheet('Footage 5-6 Dec'), ['File', 'Type', 'Seconds', 'Resolution', 'What it shows', 'Used in', 'Where it is'], rows, [14, 12, 9, 12, 46, 46, 36])
# Songs
rows = [[i + 1, a, t, f, CDN + 'previews/' + f] for i, (a, t, f) in enumerate(TRACKS)]
rows += [[len(rows) + 1, 'Extra (not on site)', 'UK Jungle (full)', 'jungle.mp3', 'etsylister server /srv/xmasfull'], [len(rows) + 2, 'Extra (not on site)', 'Punjabi track (full)', 'punjabi.mp3', 'etsylister server /srv/xmasfull']]
sheet(wb.create_sheet('Songs'), ['#', 'Album', 'Title', 'File', 'Preview / location'], rows, [5, 24, 44, 12, 80])
# Merch suppliers
rows = []
for lid, m in merch.items():
    rows.append([m.get('kind', ''), lid, m.get('price', ''), json.dumps(m.get('variants', {})), m.get('file', '')])
sheet(wb.create_sheet('Printful products'), ['Product', 'Etsy listing', 'Price GBP', 'Printful variants', 'Print file'], rows, [26, 14, 10, 40, 90])
wb.save('/srv/etsylister/work/Xmas-world_Master_List.xlsx'); print('saved', len(L), len(F), len(TRACKS), len(merch))
