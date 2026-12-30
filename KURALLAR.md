# Haftalık liste kuralları

`hafta` = listenin ait olduğu haftanın pazartesisi (Europe/Istanbul). `guncel` = hazırlandığı gün.

## Bölümler
- **film**: O hafta (pazartesi–pazar) Türkiye'de vizyona giren BÜTÜN filmler; yerli, yabancı, animasyon, korku, hepsi. Esas kaynak: boxofficeturkiye.com/takvim/YIL/ay (ör. /takvim/2027/ocak). Hafta iki aya yayılıyorsa cuma gününün ayına bakılır. Başka sitelerde farklı film varsa bu takvim esas alınır. `yer` = "Yerli · Tür, tür" ya da "Yabancı · Tür, tür". `tarih` = vizyon günü. `not` yalnız kaynakta açıkça yazan kısa konu ya da yönetmen; yoksa hiç yazılmaz.
- **muze**: `one` dışında en az 2 müze. Sırayla değişir (`gecmis.json`'daki son haftalara bakılır); yeni açılan müze varsa önce o.
- **sergi**: Eğitsel değeri olan en çok 15 İstanbul sergisi: tarih, kültür mirası, arkeoloji, bilim, sanayi, sanat tarihi, belgesel fotoğraf, çocuk ve okul gezisine uygun. Ticari galerilerdeki satış ve kişisel sanatçı sergileri alınmaz. Süresi hafta başından önce bitenler çıkar; bitmek üzere olanlar ve yeni açılanlar öne alınır. `son` = son gün, açıklanmadıysa yazılmaz. Kaynaklar: muzesergist.com/istanbul-sergileri, oggusto.com, müzelerin kendi sayfaları. Kaynaklar çelişirse çoğunluk ya da daha erken tarih.
- **kutup**: En az 2 kütüphane; o hafta duyurulmuş etkinliği varsa `not`a gün ve saatiyle yazılır.
- **one**: Tam bir kayıtta `"one": 1` (müze, sergi ya da kütüphane; film olamaz). Haftanın Etkinliği budur. Öğretmenlere ve ailelere uygun, son 8 haftada seçilmemiş olmalı.
- **kitaplar**: 3 kitap, son birkaç ayda Türkçe yayımlanmış. `tur` değerleri: "Eğitim ve psikoloji", "Çocuk ve gençlik", "Genel". Birincisi Haftanın Kitabı olur; türü haftadan haftaya değişsin. Son 8 haftadakiler yinelenmez. `not` bir iki kısa cümle.

## Yazım
Türkçe, kısa, sade. Tırnak ve kesme işareti ’ biçiminde. Kaynaktan cümle kopyalanmaz, kendi cümlesiyle yazılır. Kaynakta görülmeyen bilgi (saat, ücret, yaş) yazılmaz. Bağlantılar https olmalı. Alan adları ve biçim `kesfet.json`'daki gibi kalır.

## Bitirmeden
`python3 denetle.py --kaydet` "TAMAM" yazmalı. Hata varsa liste düzeltilir; düzelmiyorsa yüklenmez, eski liste kalır.
