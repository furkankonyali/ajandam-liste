"""kesfet.json denetimi: python3 denetle.py [--kaydet]  (hata yoksa 'TAMAM' yazar, varsa 1 ile çıkar)"""
import json, re, sys, datetime as D
h = []
d = json.load(open('kesfet.json', encoding='utf-8'))
G = re.compile(r'^20\d\d-\d\d-\d\d$')
def gun(v, ad):
    if not (isinstance(v, str) and G.match(v)): h.append(f'{ad}: tarih biçimi hatalı ({v})'); return None
    return D.date.fromisoformat(v)
if d.get('surum') != 1: h.append('surum 1 olmalı')
b = gun(d.get('hafta'), 'hafta')
if b and b.weekday() != 0: h.append('hafta bir pazartesi olmalı')
s = b + D.timedelta(6) if b else None
Y, K = d.get('yerler', []), d.get('kitaplar', [])
for x in Y:
    if x.get('k') not in ('film', 'muze', 'sergi', 'kutup'): h.append(f"tür hatalı: {x}")
    if not x.get('ad') or not x.get('yer'): h.append(f'ad ya da yer eksik: {x}')
    if x.get('url') and not x['url'].startswith('https://'): h.append(f"bağlantı https olmalı: {x['ad']}")
    if any(len(str(v)) > 400 for k, v in x.items() if k != 'url'): h.append(f"metin çok uzun: {x['ad']}")
    if x.get('k') == 'film' and b:
        t = gun(x.get('tarih'), x.get('ad'))
        if t and not b <= t <= s: h.append(f"film bu haftanın değil: {x['ad']}")
    if x.get('son') and b:
        t = gun(x['son'], x['ad'])
        if t and t < b: h.append(f"süresi bitmiş: {x['ad']}")
n = lambda k: sum(x.get('k') == k and not x.get('one') for x in Y)
if sum(bool(x.get('one')) for x in Y) != 1: h.append('tam bir tane "one": 1 olmalı')
if any(x.get('one') and x.get('k') == 'film' for x in Y): h.append('"one" film olamaz')
if n('muze') < 2: h.append('en az 2 müze (one dışında)')
if n('kutup') < 2: h.append('en az 2 kütüphane (one dışında)')
if not 1 <= n('sergi') <= 15: h.append('sergi sayısı 1-15 olmalı')
if n('film') < 1: h.append('film yok')
if len(K) != 3 or any(not all(k.get(a) for a in ('ad', 'yazar', 'yayin', 'not', 'tur')) for k in K): h.append('3 kitap, alanları dolu olmalı')
A = [(x.get('k'), x.get('ad')) for x in Y]
if len(set(A)) != len(A): h.append('yinelenen kayıt var')
# Son 8 haftada önerilen kitap ve haftanın etkinliği yinelenmesin
try: ge = json.load(open('gecmis.json', encoding='utf-8'))
except FileNotFoundError: ge = {}
eski = [v for k, v in sorted(ge.items()) if k < str(d.get('hafta'))][-8:]
for k in K:
    if any(k.get('ad') in v['kitap'] for v in eski): h.append(f"kitap son 8 haftada önerildi: {k['ad']}")
bir = next((x['ad'] for x in Y if x.get('one')), '')
if any(bir == v['one'] for v in eski): h.append(f'haftanın etkinliği son 8 haftada önerildi: {bir}')
gun(d.get('guncel'), 'guncel')
if not h and '--kaydet' in sys.argv:
    ge[d['hafta']] = {'one': bir, 'muze': [x['ad'] for x in Y if x['k'] == 'muze'], 'kutup': [x['ad'] for x in Y if x['k'] == 'kutup'], 'kitap': [k['ad'] for k in K]}
    json.dump(ge, open('gecmis.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('\n'.join(h) if h else f"TAMAM: {d['hafta']}, film {n('film')}, müze {n('muze')}, sergi {n('sergi')}, kütüphane {n('kutup')}, kitap {len(K)}")
sys.exit(bool(h))
