"""Make list_bundles2.py (23 Dec 2026): Easter, St Patrick's and Holi card bundles, same code as list_bundles.py,
plus the shop section (Bundles & Deals)."""
src = open('/srv/etsylister/list_bundles.py').read()
a = src.index('META = {'); b = src.index("COMMON = [")
META = '''META = {
    'easter': dict(title="Easter Card Bundle, {n} Personalised Easter Cards with Names, Printable Cards for Kids, Class, Family + Free Song Download",
                   langs='English', ex='Olivia, Noah, Grandma - English', samples=['easter_en', 'easter_en', 'easter_en'],
                   names=['Olivia', 'Noah', 'Grandma'], date='Easter Sunday is 28 March 2027 (Good Friday 26 March).',
                   tags=['easter cards', 'easter card bundle', 'class easter cards', 'kids easter card', 'happy easter', 'easter 2027']),
    'stpatrick': dict(title="St Patrick's Day Card Bundle, {n} Personalised Cards with Names, Printable Shamrock Cards for Class, Office + Free Song",
                      langs='English', ex="Siobhan, Liam, Aoife - English", samples=['stpatrick_en', 'stpatrick_en', 'stpatrick_en'],
                      names=['Siobhan', 'Liam', 'Aoife'], date="St Patrick's Day is Wednesday 17 March 2027.",
                      tags=['st patricks cards', 'st patricks day', 'shamrock card', 'irish card', 'class cards', 'paddys day card']),
    'holi': dict(title='Holi Card Bundle, {n} Personalised Happy Holi Cards with Names, Printable Festival of Colours Cards + Free Bollywood Song',
                 langs='English', ex='Priya, Arjun, Nani - English', samples=['holi_en', 'holi_en', 'holi_en'],
                 names=['Priya', 'Arjun', 'Nani'], date='Holi is Monday 22 March 2027 (Holika Dahan the evening before).',
                 tags=['holi cards', 'happy holi', 'holi card bundle', 'festival of colours', 'indian festival', 'holi 2027']),
}
'''
out = src[:a] + META + src[b:]
out = out.replace('"""Festival card bundles on Etsy', '"""23 Dec 2026 copy for Easter / St Patrick\'s / Holi. Festival card bundles on Etsy', 1)
out = out.replace("'should_auto_renew': 'false'}", "'should_auto_renew': 'false', 'shop_section_id': 61880335}")
out = out.replace("data={'state': 'active'})\n        print('publish'", "data={'state': 'active', 'shop_section_id': 61880335})\n        print('publish'")
assert out.count('61880335') == 2, out.count('61880335')
open('/srv/etsylister/list_bundles2.py', 'w').write(out)
print('ok list_bundles2.py')
