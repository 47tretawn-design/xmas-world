"""Patch orders.py (9 Dec 2026): a festival gift listed in free_bonus.json also yields a normal card item (FREE personalised
printable card + free song link in buyer_message), so the twice-daily order task emails the promised bonus automatically."""
p = '/srv/etsylister/orders.py'
o = open(p, encoding='utf-8').read()
if 'free_bonus' not in o:
    open(p + '.bak-bonus', 'w', encoding='utf-8').write(o)
    old = "                print(json.dumps(merch_pf.order(d, rc, tx), ensure_ascii=False)); handled.add(key); continue\n"
    assert old in o
    new = old.replace("; continue\n", "\n") + """                try:  # FREE card + song promised on festival gift listings (free_bonus.json), 9 Dec 2026
                    B = json.load(open(os.path.join(HERE, 'free_bonus.json')))
                    kind = d['merch'][str(tx.get('listing_id'))].get('kind')
                    nm = name_of(tx)
                    if kind in B and nm:
                        import festbundle
                        card = B[kind]['card']; th = card.rsplit('_', 1)[0]
                        fest = {'ramadan': 'eid', 'seollal': 'lunar'}.get(th, th)
                        s = festbundle.songs().get(festbundle.song_key(fest, B[kind].get('lang', 'en'))) or {}
                        first = (rc.get('name') or '').split(' ')[0] or 'there'
                        print(json.dumps({'receipt_id': rc['receipt_id'], 'transaction_id': tx['transaction_id'], 'card': card, 'name': nm,
                                          'buyer': rc.get('name'), 'qty': 1, 'buyer_email': rc.get('buyer_email'), 'pdf': draw(card, nm),
                                          'buyer_message': (f"Hi {first}, thank you for your order! Your gift is being printed now. As promised, here is your FREE "
                                                            f"personalised printable card (download link below - print on A4, 'Fit to page', fold in half) and your "
                                                            f"FREE song, '{s.get('title', 'Xmas-world song')}': {s.get('url', 'https://www.xmas-world.com/music.html')} "
                                                            "- from Urvesh at Xmas-world")}, ensure_ascii=False))
                except Exception as e:
                    print(json.dumps({'receipt_id': rc.get('receipt_id'), 'note': f'FREE BONUS card not made: {e}'}))
                continue
"""
    o = o.replace(old, new, 1)
    open(p, 'w', encoding='utf-8').write(o)
import ast; ast.parse(open(p).read()); print('patched', 'free_bonus' in open(p).read())
