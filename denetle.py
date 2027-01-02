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
    if any(k.get('ad') in v['kitap'] for hf, v in ge.items() if hf < str(d.get('hafta'))): h.append(f"kitap daha önce önerildi: {k['ad']}")
# Akademi Postası her sayıda farklı yer önersin: en az bir müze ve bir kütüphane son 12 haftada çıkmamış olmalı
on2 = [v for hf, v in sorted(ge.items()) if hf < str(d.get('hafta'))][-12:]
for tk, ad2 in (('muze', 'müze'), ('kutup', 'kütüphane')):
    if not any(y.get('k') == tk and all(y['ad'] not in v[tk] for v in on2) for y in Y): h.append(f'son 12 haftada çıkmamış en az 1 {ad2} olmalı')
bir = next((x['ad'] for x in Y if x.get('one')), '')
if any(bir == v['one'] for v in eski): h.append(f'haftanın etkinliği son 8 haftada önerildi: {bir}')
gun(d.get('guncel'), 'guncel')
# aile.json: Zeynep'in Keşfet sayfası (animasyon ve aile filmleri, diziler, çocuk atölyeleri)
a = json.load(open('aile.json', encoding='utf-8'))
if a.get('surum') != 1 or a.get('hafta') != d.get('hafta'): h.append('aile.json: surum 1, hafta kesfet.json ile aynı olmalı')
gun(a.get('guncel'), 'aile guncel')
BEL = ('İBB', 'Üsküdar', 'Ümraniye', 'Kadıköy', 'Ataşehir', 'Güngören', 'Fatih', 'Eyüpsultan', 'Çekmeköy')
for k in ('film', 'dizi', 'atolye', 'belediye'):
    l = a.get(k, [])
    if not 1 <= len(l) <= 40: h.append(f'aile {k}: 1-40 kayıt olmalı')
    if len({x.get('ad') for x in l}) != len(l): h.append(f'aile {k}: yinelenen kayıt var')
    for x in l:
        if not x.get('ad') or not x.get('yer'): h.append(f'aile {k}: ad ya da yer eksik: {x}')
        if x.get('url') and not x['url'].startswith('https://'): h.append(f"aile: bağlantı https olmalı: {x['ad']}")
        if k == 'belediye':
            if x.get('bel') not in BEL: h.append(f"belediye adı hatalı: {x}")
            if x.get('saat') and not re.match(r'^\d\d:\d\d$', x['saat']): h.append(f"saat SS:DD olmalı: {x['ad']}")
            if x.get('tarih') and b and x['tarih'] < b.isoformat() and not x.get('son'): h.append(f"belediye: günü geçmiş: {x['ad']}")
        if any(len(str(v)) > 400 for q, v in x.items() if q != 'url'): h.append(f"aile: metin çok uzun: {x['ad']}")
        if k == 'film' or x.get('tarih'):
            t = gun(x.get('tarih'), x.get('ad'))
            if k == 'film' and t and b and not b - D.timedelta(42) <= t <= b + D.timedelta(100): h.append(f"aile filmi aralık dışında: {x['ad']}")
        if x.get('son') and b:
            t = gun(x['son'], x['ad'])
            if t and t < b: h.append(f"aile: süresi bitmiş: {x['ad']}")
# ydt.json: Zeynep'in Sınav sayfası (YDT soruları ve kelimeler)
KONU = ('Kelime Bilgisi', 'Dil Bilgisi', 'Cloze Test', 'Cümle Tamamlama', 'Çeviri', 'Paragraf', 'Diyalog Tamamlama', 'Yakın Anlamlı Cümle', 'Paragraf Tamamlama', 'Duruma Uygun İfade', 'Anlam Bütünlüğü')
i = json.load(open('ydt.json', encoding='utf-8'))
if i.get('surum') != 1 or i.get('hafta') != d.get('hafta'): h.append('ydt.json: surum 1, hafta kesfet.json ile aynı olmalı')
gun(i.get('guncel'), 'ydt guncel')
SO, KE = i.get('sorular', []), i.get('kelimeler', [])
bu = [x for x in SO if x.get('hafta') == i.get('hafta')]
if str(i.get('hafta')) >= '2027-01-04':
    if len(bu) != 7: h.append(f'ydt: bu haftaya tam 7 soru gerekir, {len(bu)} var')
    if len({x.get('tur') for x in bu}) < 5: h.append('ydt: bu haftanın sorularında en az 5 ayrı tür olmalı')
    if len({x.get('dogru') for x in bu}) < 3: h.append('ydt: doğru şıklar dağıtılmalı')
if len(SO) > 84: h.append('ydt: en çok 84 soru (son 12 hafta)')
if len({x.get('id') for x in SO}) != len(SO) or len({(x.get('metin'), x.get('soru')) for x in SO}) != len(SO): h.append('ydt: yinelenen soru')
for x in SO:
    c = x.get('sec') or []
    if not all(x.get(q) for q in ('id', 'hafta', 'soru', 'cozum')) or x.get('tur') not in KONU: h.append(f"ydt: alan eksik ya da tür hatalı: {x.get('id')}")
    if len(c) != 5 or len(set(c)) != 5 or x.get('dogru') not in range(5): h.append(f"ydt: 5 ayrı şık ve dogru 0-4 olmalı: {x.get('id')}")
    if any(len(str(v)) > 1500 for v in x.values()): h.append(f"ydt: metin çok uzun: {x.get('id')}")
if len(KE) > 600 or len({x.get('k') for x in KE}) != len(KE): h.append('ydt: yinelenen ya da çok fazla kelime')
if any(not all(x.get(q) for q in ('k', 'a', 'o')) for x in KE): h.append('ydt: kelimede k, a, o dolu olmalı')
# ing.json: Furkan'ın İngilizce sayfası (dört düzey: 0 A2, 1 B1, 2 B2, 3 C1)
g = json.load(open('ing.json', encoding='utf-8'))
if g.get('surum') != 1 or g.get('hafta') != d.get('hafta'): h.append('ing.json: surum 1, hafta kesfet.json ile aynı olmalı')
gun(g.get('guncel'), 'ing guncel')
yt = [x for x in g['test'] if x.get('hafta') == g.get('hafta')]
if [sum(x.get('sv') == v for x in yt) for v in range(4)] != [3, 3, 3, 3]: h.append('ing: bu haftanın testinde her düzeyden tam 3 soru olmalı')
for k, al, en in (('test', 'id', 48), ('kelime', 'k', 900), ('cumle', 'id', 700), ('soru', 'id', 700)):
    l = g[k]
    if len(l) > en: h.append(f'ing {k}: en çok {en} kayıt')
    if len({x.get(al) for x in l}) != len(l): h.append(f'ing {k}: yinelenen {al}')
    if any(x.get('sv') not in range(4) for x in l): h.append(f'ing {k}: sv 0-3 olmalı')
    if any(len(str(v)) > 1500 for x in l for v in x.values()): h.append(f'ing {k}: metin çok uzun')
if len({(x.get('metin'), x['soru']) for x in g['soru'] + g['test']}) != len(g['soru'] + g['test']): h.append('ing: aynı soru iki kez var')
for x in g['soru'] + g['test']:
    c = x.get('sec') or []
    if not 4 <= len(c) <= 5 or len(set(c)) != len(c) or x.get('dogru') not in range(len(c)): h.append(f"ing: şıklar hatalı: {x.get('id')}")
for x in g['soru']:
    if not x.get('cozum'): h.append(f"ing: çözüm yok: {x.get('id')}")
if any(not all(x.get(q) for q in ('k', 'a', 'o')) for x in g['kelime']) or any(not all(x.get(q) for q in ('id', 'tr', 'en')) for x in g['cumle']): h.append('ing: kelime ya da cümlede boş alan')
# Kabul edilen karşılıklar: ilk listedeki 48 cümle ile 80 kelimeninki uygulamanın içinde, yenilerinki burada olmalı
def sayac(p):
    """(a|b) ve [a] kalıbının kaç cümleye açıldığı; ayraç hatasında 0"""
    i = 0
    def dizi(son):
        nonlocal i
        top, o = 0, 1
        while i < len(p):
            c = p[i]; i += 1
            if c == son: return top + o
            if c == '|': top += o; o = 1
            elif c in '([': o *= dizi(')' if c == '(' else ']') + (c == '[')
            elif c in ')]': raise ValueError
        if son: raise ValueError
        return top + o
    try: return dizi('')
    except ValueError: return 0
metin = lambda l, n: isinstance(l, list) and 1 <= len(l) <= n and all(isinstance(t, str) and t.strip() for t in l)
if sum('kb' not in x for x in g['cumle']) > 48: h.append('ing cumle: yeni cümlelerde kb (kabul edilen çeviriler) olmalı')
if sum('es' not in x for x in g['kelime']) > 80: h.append('ing kelime: yeni kelimelerde es (kabul edilen karşılıklar) olmalı')
for x in g['cumle']:
    if 'kb' in x and (not metin(x['kb'], 8) or not all(map(sayac, x['kb'])) or sum(map(sayac, x['kb'])) > 1500): h.append(f"ing cumle: kb hatalı: {x.get('id')}")
for x in g['kelime']:
    if 'es' in x and not metin(x['es'], 10): h.append(f"ing kelime: es hatalı: {x.get('k')}")
if not h and '--kaydet' in sys.argv:
    ge[d['hafta']] = {'one': bir, 'muze': [x['ad'] for x in Y if x['k'] == 'muze'], 'kutup': [x['ad'] for x in Y if x['k'] == 'kutup'], 'kitap': [k['ad'] for k in K]}
    json.dump(ge, open('gecmis.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('\n'.join(h) if h else f"TAMAM: {d['hafta']}, film {n('film')}, müze {n('muze')}, sergi {n('sergi')}, kütüphane {n('kutup')}, kitap {len(K)}; aile: film {len(a['film'])}, dizi {len(a['dizi'])}, atölye {len(a['atolye'])}, belediye {len(a.get('belediye', []))}; YDT: soru {len(SO)}, kelime {len(KE)}; İngilizce: test {len(yt)}, kelime {len(g['kelime'])}, cümle {len(g['cumle'])}, soru {len(g['soru'])}")
sys.exit(bool(h))
