# Haftalık liste kuralları

`hafta` = listenin ait olduğu haftanın pazartesisi (Europe/Istanbul). `guncel` = hazırlandığı gün.

## Bölümler
- **film**: O hafta (pazartesi–pazar) Türkiye'de vizyona giren BÜTÜN filmler; yerli, yabancı, animasyon, korku, hepsi. Esas kaynak: boxofficeturkiye.com/takvim/YIL/ay (ör. /takvim/2027/ocak). Hafta iki aya yayılıyorsa cuma gününün ayına bakılır. Başka sitelerde farklı film varsa bu takvim esas alınır. `yer` = "Yerli · Tür, tür" ya da "Yabancı · Tür, tür". `tarih` = vizyon günü. `not` yalnız kaynakta açıkça yazan kısa konu ya da yönetmen; yoksa hiç yazılmaz.
- **muze**: `one` dışında en az 2 müze. Sırayla değişir (`gecmis.json`'daki son haftalara bakılır); yeni açılan müze varsa önce o.
- **sergi**: Eğitsel değeri olan en çok 15 İstanbul sergisi: tarih, kültür mirası, arkeoloji, bilim, sanayi, sanat tarihi, belgesel fotoğraf, çocuk ve okul gezisine uygun. Ticari galerilerdeki satış ve kişisel sanatçı sergileri alınmaz. Süresi hafta başından önce bitenler çıkar; bitmek üzere olanlar ve yeni açılanlar öne alınır. `son` = son gün, açıklanmadıysa yazılmaz. Kaynaklar: muzesergist.com/istanbul-sergileri, oggusto.com, müzelerin kendi sayfaları. Kaynaklar çelişirse çoğunluk ya da daha erken tarih.
- **kutup**: En az 2 kütüphane; o hafta duyurulmuş etkinliği varsa `not`a gün ve saatiyle yazılır.
- **one**: Tam bir kayıtta `"one": 1` (müze, sergi ya da kütüphane; film olamaz). Haftanın Etkinliği budur. Öğretmenlere ve ailelere uygun, son 8 haftada seçilmemiş olmalı.
- **kitaplar**: 3 kitap, son birkaç ayda Türkçe yayımlanmış. `tur` değerleri: "Eğitim ve psikoloji", "Çocuk ve gençlik", "Genel". Birincisi Haftanın Kitabı olur; türü haftadan haftaya değişsin. Daha önce önerilen kitap (`gecmis.json`’daki bütün haftalar) bir daha önerilmez. `not` bir iki kısa cümle.

- **Akademi Postası**: Okul bülteni bu listeden bir müze, bir sergi, bir belediye etkinliği ya da kütüphane ve üç kitap alır; her sayıda farklı olmalıdır. Bu yüzden her hafta en az 1 müze ve 1 kütüphane son 12 haftada hiç çıkmamış olmalı. Müzelerde ziyaret günü ve ücret kaynakta varsa `not`a yazılır.

## aile.json (ailece bakılacaklar)
`hafta` ve `guncel` kesfet.json ile aynı. Dört liste vardır, her hafta güncellenir; hâlâ geçerli kayıtlar korunur.
- **film**: Son altı haftada vizyona giren ve önümüzdeki üç ayda girecek animasyon ve aile filmleri (Box Office Türkiye takvimi; her ayın sayfasına bakılır). Tarihi değişen düzeltilir, takvimden kalkan çıkarılır. `yer` = tür. Korku ve yetişkin filmi alınmaz. Animasyon değilse `not`a "yaş işaretine bakın" yazılır.
- **dizi**: Yeni başlayan ya da başlayacak aile dizileri, çocuk ve animasyon dizileri (TRT, tabii, Netflix, Disney+ vb.). `yer` = kanal ya da platform, biliniyorsa gün ve saat. `tarih` = başlangıç; süren dizide yazılmaz. Biten dizi çıkar.
- **atolye**: İstanbul'daki çocuk ve aile atölyeleri, çocuk tiyatroları ve kütüphane çocuk etkinlikleri. Yaş, gün, saat yalnız kaynakta varsa `not`a yazılır; `son` = son gün. Sürekli program sayfaları `son` olmadan kalabilir. Hayvan gösterileri alınmaz.
- **belediye**: İBB, Üsküdar, Ümraniye, Kadıköy, Ataşehir, Güngören, Fatih, Eyüpsultan ve Çekmeköy belediyelerinin etkinlikleri; en çok 25 kayıt. Önce çocuk ve aile etkinlikleri (çocuk tiyatrosu, çocuk operası, atölye, konser, şenlik); yetişkin tiyatrosu ve parti etkinliği alınmaz. Hafta başından sonraki dört hafta. Bir belediyeden en çok 8 kayıt. Günü geçenler çıkar.
  Alanlar: `bel` (yukarıdaki adlardan biri, aynen), `tarih`, varsa `saat` ("20:00"), `ad`, `yer` (salon), `not`, `url`. Her hafta süren programda `tarih` yazılmaz. `ad` yinelenmez.
  Bakılacak yerler: maximagazin/birgun gibi haberlerde "İBB ücretsiz konser" ve kultur.istanbul; uskudarkultursanat.com/etkinlikler; umraniye.bel.tr; hkckm.kadikoy.bel.tr/Etkinlik, ckm.kadikoy.bel.tr/Etkinlik, sureyyaoperasi.kadikoy.bel.tr/tr/programlar; atasehir.bel.tr/guncel/etkinlikler; fatih.bel.tr/tr/main/kultursanat; kultursanat.eyupsultan.bel.tr; cekmekoy.bel.tr/etkinlikler. Sayfası okunamayan ya da etkinliği bulunamayan belediye için kayıt uydurulmaz, boş geçilir.

## ydt.json (Zeynep'in Sınav sayfası)
- Her hafta **7 yeni soru** ve **20 yeni kelime** eklenir. Son 12 haftanın soruları kalır, daha eskisi çıkar; kelimeler birikir.
- Soru alanları: `id` (hafta-sıra, "2027-01-04-1"), `hafta` (o pazartesi), `tur`, gerekiyorsa `metin`, `soru`, `sec` (5 şık), `dogru` (0-4), `cozum` (Türkçe).
- `tur` şunlardan biri: Kelime Bilgisi, Dil Bilgisi, Cloze Test, Cümle Tamamlama, Çeviri, Paragraf, Diyalog Tamamlama, Yakın Anlamlı Cümle, Paragraf Tamamlama, Duruma Uygun İfade, Anlam Bütünlüğü. Haftada en az 5 ayrı tür, en az 1 paragraf.
- Sorular **özgün** yazılır; çıkmış sorular ve yayınevi soruları kopyalanmaz. Düzey YDT (B2). Konular genel kültür, bilim, tarih, çevre, günlük yaşam; tartışmalı siyaset, şiddet ve cinsellik olmaz.
- Tek doğru şık olmalı: yazdıktan sonra her soru doğru şıkka bakmadan baştan çözülür, ikinci bir şık da savunulabiliyorsa soru değiştirilir. Çözüm doğru şıkkın nedenini ve en güçlü çeldiricinin neden yanlış olduğunu 2-4 cümleyle anlatır. Doğru şıklar A-E arasında dağıtılır.
- Kelime alanları: `k` (İngilizce), `a` (Türkçe anlam), `o` (kısa örnek cümle). Daha önce eklenen kelime yinelenmez.

## ing.json (Furkan'ın İngilizce sayfası)
- Dört düzey vardır: `sv` 0 = A2, 1 = B1, 2 = B2, 3 = C1. Her pazartesi kısa bir seviye testi yapılır, haftanın çalışması o düzeyden seçilir. Hangi düzeyde olduğu bu depoda bilinmez, bu yüzden dört düzeye de eklenir.
- Her hafta eklenir: **test** 12 yeni soru (her düzeyden tam 3, `hafta` o pazartesi); her düzey için **15 kelime, 12 cümle, 12 soru**. Eski kelime, cümle ve sorular kalır; testlerin yalnız son 4 haftası kalır.
- Alanlar: test `id` ("2027-01-04-t1"), `hafta`, `sv`, `soru`, `sec` (4 şık), `dogru` (0-3). soru: `id` ("2027-01-04-s1"), `sv`, gerekirse `metin`, `soru`, `sec`, `dogru`, `cozum` (Türkçe, 1-3 cümle). kelime: `sv`, `k`, `a` (Türkçe), `o` (örnek cümle). cumle: `id` ("2027-01-04-c1"), `sv`, `tr`, `en` (örnek çeviri).
- Sorular özgün yazılır, tek doğru şık olur; yazdıktan sonra doğru şıkka bakmadan yeniden çözülür, ikinci bir şık da savunulabiliyorsa değiştirilir. Doğru şıklar dağıtılır. Test soruları düzeyi gerçekten ayırmalı: A2 sorusu temel, C1 sorusu ileri yapı ya da sözcük.
- Çeviri cümleleri doğal Türkçe olur; eğitim, aile, kitap, günlük yaşam konuları ağırlıktadır.
- Kelime, cümle ve soru yinelenmez.
- Cevapları uygulama kendisi değerlendirir, bu yüzden **her yeni cümle ve kelimeye kabul edilen karşılıklar** yazılır:
  - cumle `kb`: `en` dışında doğru sayılacak çeviriler, 1-8 kalıp. `(a|b)` seçenek, `[a]` isteğe bağlı parça demektir: `"(By the time|When) you (arrive|come) I will have (finished|completed) the report"`. Kısaltma açık yazılır (I will, do not), nokta ve virgül konmaz. Eş anlamlı kelimeler, yan cümlenin başa ve sona alınmış hâli, aynı anlamı veren başka yapılar eklenir. Dil bilgisi yanlış ya da anlamı, zamanı farklı olan çeviri eklenmez. Açılınca cümle başına en çok 1500 çeviri çıkmalı.
  - kelime `es`: `a` dışında kabul edilecek Türkçe karşılıklar, 1-10 kısa madde: `["nasihat", "öneri"]`. Yalnız o kelimenin gerçek anlamları yazılır, yakın ama farklı anlamlar yazılmaz.

## Yazım
Türkçe, kısa, sade. Tırnak ve kesme işareti ’ biçiminde. Kaynaktan cümle kopyalanmaz, kendi cümlesiyle yazılır. Kaynakta görülmeyen bilgi (saat, ücret, yaş) yazılmaz. Bağlantılar https olmalı. Alan adları ve biçim `kesfet.json`'daki gibi kalır.

## Bitirmeden
`python3 denetle.py --kaydet` "TAMAM" yazmalı. Hata varsa liste düzeltilir; düzelmiyorsa yüklenmez, eski liste kalır.
