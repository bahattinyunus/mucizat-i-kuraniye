# mucizat-i-kuraniye

![Mucizat-ı Kur'aniye](assets/images/hero-banner.jpg)

> **"Kur'an'ın tarifini soruyorsun. İşte o, bu kitab-ı kebir-i kâinatın bir tercüme-i ezeliyesi; ve âyât-ı tekvîniyeyi okuyan mütenevvi dillerinin tercüman-ı ebedîsi; ve şu âlem-i gayb ve şehadet kitabının müfessiri; ve zeminde ve gökte gizli esma-i İlâhiyenin manevî hazinelerinin keşşafı; ve sutûr-u hâdisatın altında muzmer hakâikın miftahı..."**  
> — *Bediüzzaman Said Nursî, Sözler — Yirmi Beşinci Söz (Mukaddime / Birinci Şuâ)*

`mucizat-i-kuraniye`, Kur'an-ı Kerim'in beşer kelamı olamayacağını ve İlâhî hitap olduğunu gösteren delilleri **Mucizat-ı Kur'aniye** ve **Risale-i Nur Külliyatı** metodolojisiyle, klasik Arap belagatı/*i'câz* geleneği ve çağdaş semantik/bütünlük araştırmalarıyla birlikte indeksleyen açık kaynaklı bir araştırma ve dokümantasyon deposudur. Metin içi tutarlılık, belagat ve nazım analizi, *câmi'iyet*, tarihî-gaybî haberler, zamanüstü tazelik (*şebabet*), bireysel/toplumsal terbiye, medeniyet dönüşümü ve kâinat kitabıyla kurulan irtibat; dağınık alıntılar veya sloganvari özetler yerine katmanları ayrılmış, denetlenebilir ve doğrulanabilir referans yapılarıyla ele alınır.

Bu ana kılavuz; depodaki yedi delil modülünün mimari omurgasını, klasik ve modern *i'câzü'l-Kur'ân* literatürüyle kurulan köprüleri, vaka incelemelerini, karşılaştırmalı *mizan/muvazene* tablolarını, sık sorulan metodolojik soruları, kavram sözlüğünü ve katkı protokolünü tek bir başvuru noktasında birleştirir.

| Kapsam | Değer |
| :--- | :--- |
| **Ana Delil Modülleri** | `8` katmanlı modül ([docs/00](docs/00-mahiyet-ve-tarif.md) – [docs/07](docs/07-sure-butunlugu-ve-semantik.md)) |
| **İndekslenmiş Kur'an Atfı** | `58` benzersiz `Sure:Ayet` referansı (modüller genelinde `69` atıf; [ayet-ve-sure-haritasi.md](kaynakca/ayet-ve-sure-haritasi.md)) |
| **Kırk Vecih ve Risale İndeksi** | `40` vecih tam haritası ([kirk-vecih-haritasi.md](kaynakca/kirk-vecih-haritasi.md)) · `19` külliyat bölümü ([risale-i-nur-indeksi.md](kaynakca/risale-i-nur-indeksi.md)) |
| **Literatür Köprüsü** | Klasik Arap belagatı ve usul (*Rummânî, Hattâbî, Bâkıllânî, Cürcânî, Gazzâlî, Zemahşerî, Kâdî Iyâz, Râzî, Sekkâkî, Kazvînî, Şâtıbî, Zerkeşî, Bikâî, Suyûtî*) ve çağdaş araştırmalar (*Bediüzzaman, Râfiî, Draz, Izutsu*) |
| **Görsel Atlas** | `5` sembolik levha (`assets/images/` altında, *Nano Banana* ile üretildi) |
| **Otomasyon ve Arama CLI** | `python scripts/check-refs.py --stats` · `python scripts/search-index.py` · GitHub Actions CI |
| **Lisans** | MIT ([LICENSE](LICENSE)) |

---

## İçindekiler

1. [Proje Vizyonu, Kapsam ve Okuma Rotaları](#proje-vizyonu-kapsam-ve-okuma-rotaları)
2. [Epistemolojik ve Metodolojik Çerçeve](#epistemolojik-ve-metodolojik-çerçeve)
3. [Klasik ve Çağdaş İ'câzü'l-Kur'ân Araştırma Geleneği](#klasik-ve-çağdaş-icâzül-kurân-araştırma-geleneği)
4. [Yirmi Beşinci Söz Mimari Haritası, Kırk Vecih ve Makâsıd-ı Erbaa](#yirmi-beşinci-söz-mimari-haritası-kırk-vecih-ve-makâsıd-ı-erbaa)
5. [Yedi Ana Delil Modülünün Derinlemesine Özeti](#yedi-ana-delil-modülünün-derinlemesine-özeti)
6. [Seçilmiş Kaynaklı Alıntılar ve Vaka İncelemeleri Antolojisi](#seçilmiş-kaynaklı-alıntılar-ve-vaka-incelemeleri-antolojisi)
7. [Delil Matrisi ve Karşılaştırmalı Muvazene Panosu](#delil-matrisi-ve-karşılaştırmalı-muvazene-panosu)
8. [Sık Sorulan Sorular ve Metodolojik Netleştirmeler](#sık-sorulan-sorular-ve-metodolojik-netleştirmeler)
9. [Temel Kavramlar ve Kavram Sözlüğü](#temel-kavramlar-ve-kavram-sözlüğü)
10. [Dizin Yapısı, İndeks Dağılımı ve Görsel Atlas](#dizin-yapısı-indeks-dağılımı-ve-görsel-atlas)
11. [Kapsamlı Kaynakça ve Referans Standartları](#kapsamlı-kaynakça-ve-referans-standartları)
12. [İçerik Ekleme, Doğrulama Protokolü ve Yol Haritası](#içerik-ekleme-doğrulama-protokolü-ve-yol-haritası)
13. [Sınırlar, Atıf ve Lisans](#sınırlar-atıf-ve-lisans)

---

## Proje Vizyonu, Kapsam ve Okuma Rotaları

Bu depo, apologetik veya sloganvari bir özet değil; **kaynaklı, katmanları ayrılmış ve denetlenebilir bir delil arşivi** olmayı hedefler:

- **İ'cazın Çok Katmanlı Sunumu:** Belagat ve nazımdan *câmi'iyet*e, *ihbar-ı gaybî*den *şebabet ve tazelik*e, toplumsal *terbiye*den *âyât-ı tekvîniye* okumalarına kadar tüm boyutları ayrı ve birbirine bağlı modüllerde toplamak.
- **Risale-i Nur İspat Dili:** Temsil, kıyas, *mizan* (ölçü) ve *muvazene* (mukayese) tekniklerini modern okuyucunun ve araştırmacının adım adım izleyebileceği şemalara ve karşılaştırma tablolarına dönüştürmek.
- **Ayet–Risale–Literatür Köprüsü:** Her iddiayı sure/ayet numarası, külliyat bölümü (alt başlık düzeyinde) ve klasik/çağdaş *i'câz* literatüründeki karşılıklarıyla (*Cürcânî, Bâkıllânî, Sekkâkî, Gazzâlî, Şâtıbî* ile *25. Söz, İşârâtü'l-İ'câz, 12. Söz, 20. Söz, 19. Mektup*) eşleştirmek.
- **Tekrarlanabilir Arşivleme:** Markdown tabanlı, versiyonlanabilir, otomatik bağlantı/başlık/referans denetimli ve Pull Request incelemesine açık sürdürülebilir bir metin ve indeks yapısı kurmak.

Bu yaklaşım iki tamamlayıcı omurgayı birleştirir:

1. **Klasik Arap *İ'câz* ve Belagat Geleneği:** Kelimelerin tekil sözlük değerinden ziyade nahiv/sözdizimi ve anlam örgüsü (*nazm*), cümle bağlantıları, sure bütünlüğü (*vahdetü's-sûre*) ve *muktezâ-yı hâl* uyumu üzerine kurulu edebî-kelamî tahlil.
2. **Risale-i Nur İspat Metodolojisi:** Dil ve belagat katmanını tek başına bırakmayıp *câmi'iyet*, *şebabet*, *ihbar-ı gaybî*, *tedricî terbiye*, *medeniyet muvazenesi* ve *mânâ-yı harfî* eksenleriyle bütüncül bir akıl–kalp–tarih okumasına dönüştüren çerçeve.

### Rehberli Okuma Rotaları

Depoyu ilk kez inceleyen okuyucular ve araştırmacılar, ilgi alanlarına göre aşağıdaki rotalardan birini izleyebilir:

| Okuyucu Profili | Önerilen Sıra | Odaklanılacak Kaynak Dosyalar |
| :--- | :--- | :--- |
| **Genel Giriş ve Bütüncül Bakış** | `00` → `02` → `04` → `05` | [Mahiyet](docs/00-mahiyet-ve-tarif.md) · [Câmi'iyet](docs/02-camiiyet-ve-hikmet.md) · [Şebabet](docs/04-sebabet-ve-tazelik.md) · [Terbiye](docs/05-terbiye-ve-medeniyet.md) |
| **Belagat, Nazım ve Semantik** | `00` → `01` → `07` → *Klasik Notlar* | [Belagat](docs/01-belagat-ve-fesahat.md) · [Sure Bütünlüğü ve Semantik](docs/07-sure-butunlugu-ve-semantik.md) · [Klasik Belagat Notları](kaynakca/klasik-belagat-notlari.md) |
| **Tarih, Gayb ve Sosyoloji** | `03` → `05` → `04` → *Risale İndeksi* | [İhbar-ı Gaybî](docs/03-ihbar-i-gaybi.md) · [Terbiye ve Medeniyet](docs/05-terbiye-ve-medeniyet.md) · [Risale-i Nur İndeksi](kaynakca/risale-i-nur-indeksi.md) |
| **Bilim, Felsefe ve Kâinat Okuması** | `00` → `06` → `02` → `04` | [Mahiyet](docs/00-mahiyet-ve-tarif.md) · [Kâinat ve İlmî İşaretler](docs/06-kainat-ve-ilmi-isaretler.md) · [Câmi'iyet](docs/02-camiiyet-ve-hikmet.md) |

### Kapsam Sınırları: Ne Hedefler, Neden Kaçınır?

| Deponun Hedeflediği | Deponun Bilinçli Olarak Kaçındığı |
| :--- | :--- |
| Açık lafzî, bağlamsal ve tarihî olarak sınanabilir ayet–delil eşleştirmeleri | Kaynaksız, bağlamından koparılmış veya doğrulanamayan alıntılar |
| *Hidayet vs. Fen* ilkesine sadık *işarî* ve *icmalî* kâinat okumaları | Geçici bilimsel hipotezleri ayetlere mutlak hakikat gibi bindiren *konkordizm* |
| Kur'an lafzı/meali, Risale-i Nur şerhi ve derleyici notunun görsel ayrımı | Yorum, şerh ve kişisel kanaatlerin doğrudan ayet hükmü gibi sunulması |
| Eser, bölüm ve alt başlık düzeyinde kalıcı referans (`25. Söz, Üçüncü Nur`) | Baskıya göre değişen çıplak sayfa numaraları veya *"Risale'de geçiyor"* belirsizliği |
| Klasik kelam, belagat ve modern semantikle yapıcı diyalog | Tartışmalı ebced/sayısal mucize spekülasyonlarını temel itikadî delil saymak |

---

## Epistemolojik ve Metodolojik Çerçeve

Depoya giren her dosya, şablon ([DELIL_SABLONU.md](katkida-bulunma/DELIL_SABLONU.md)) ve doğrulama betiği ([check-refs.py](scripts/check-refs.py)) aracılığıyla şu dört ilkeye bağlı kalır:

1. **Hidayet vs. Fen Ayrımı:** Kur'an bir fizik, astronomi veya biyoloji ders kitabı değildir; temel gayesi hidayet, marifetullah ve ubudiyettir. Kâinata dair ifadeler *"işarî"* ve *"icmalî"* çerçevede okunur; geçici bilimsel hipotezlerin zorlama *konkordizmine* (zoraki eşleştirmesine) yaslanılmaz.
2. **İç Tutarlılık ve Tahaddi Analizi:** Meydan okuma (*tahaddi*) ayetleri, tarihsel nüzul bağlamı ve Arap belagat geleneğindeki karşılıklarıyla birlikte değerlendirilir.
3. **Referans Disiplini:** *"Risale'de geçiyor"* ifadesi tek başına yeterli değildir; eser adı, Söz/Mektup/Şuâ/Lem'a numarası ve ilgili alt başlık (*Şuâ, Makam, Şule, Nur, Esas, Nükte, Fıkra*) belirtilir.
4. **Şerh ve Metin Ayrımı:** Kur'an lafzı/meal özeti, Risale-i Nur şerhi, klasik/çağdaş literatür notu ve derleyici yorumu yapısal olarak ayrı başlıklar altında tutulur.

### İlkelerin Uygulama Kıyaslaması

| İlke | Doğru Uygulama (Depo Standardı) | Hatalı Uygulama (Kaçınılan Yaklaşım) |
| :--- | :--- | :--- |
| **Hidayet vs. Fen** | "`51:47` ayeti göğün genişliğine/genişletilmesine *işarî* bir uyum gösterir; kesin kozmoloji denklemi yerine geçmez." | "`51:47` modern astrofizikteki X modelinin doğrudan matematiksel ispatıdır." |
| **İç Tutarlılık ve Tahaddi** | "`52:33-34` → `17:88` → `11:13` → `10:38` → `2:23-24` sırasıyla kapsam daralmasını nüzul bağlamında tahlil etmek." | "Ayetin Arapça tercümesi çok güzeldir, demek ki eşi yazılamaz" biçiminde tek cümlelik özet. |
| **Referans Disiplini** | "*Sözler — Yirmi Beşinci Söz (İkinci Şule, Üçüncü Nur)*" ve `30:2-4` formatında kesin atıf. | "Risale'nin bir yerinde Rûm zaferi anlatılır" veya yalnızca sayfa numarası vermek. |
| **Şerh ve Metin Ayrımı** | Kur'an meal özetini *Bölüm 2*, Risale şerhini *Bölüm 3*, araştırmacı uyarısını *Bölüm 6* altında ayırmak. | Müfessir veya derleyici yorumunu tırnak içinde ayet metniymiş gibi aktarmak. |

### Dört Katmanlı Kanıt Mimarisi

Depodaki her delil modülü, bilgi kaynaklarının hiyerarşisini korumak için şu dört katmandan oluşur:

```mermaid
flowchart TD
    L1["1. Kur'an Referans Katmanı (Sure:Ayet, Meal Özeti ve Nüzul Bağlamı)"] --> L2["2. Risale-i Nur Şerh Katmanı (25. Söz, İşârâtü'l-İ'câz, 12/20. Söz, 19. Mektup)"]
    L2 --> L3["3. Klasik ve Çağdaş Literatür Köprüsü (Cürcânî, Bâkıllânî, Gazzâlî, Şâtıbî, Draz, Izutsu)"]
    L3 --> L4["4. Derleyici Notu ve Metodolojik Sınırlar (Hidayet vs. Fen, Yanlışlanabilirlik, Kapsam)"]
```

### Klasik Epistemolojik Temellendirme: Din ve Doğa Bilimleri Sınırı

*Hidayet vs. Fen* ilkesi modern bir savunma refleksi değil; klasik İslam düşüncesinin köklü bir metodolojik ihtiyatıdır. İmam Gazzâlî (ö. 505/1111), *Tehâfütü'l-Felâsife* adlı eserinin mukaddime bölümünde ay ve güneş tutulması gibi hesâbî/geometrik burhana dayanan doğa olaylarının din adına inkâr edilmesinin dine en büyük zararı vereceğini açıkça vurgular:

> **"Bu konuları iptal etmek için tartışmaya girmenin dinî bir vecibe olduğunu zanneden kimse, dine karşı suç işlemiş ve dinin durumunu zayıflatmış olur. Zira bu hususlar hesâbî ve geometrik burhanlara (kesin kanıtlara) dayanmaktadır ve o konuda şüphe yoktur... Şeriata şeriat yolunun dışında yardım etmek isteyen kimsenin zararı, şeriata darbe vurmak isteyen kişinin zararından daha çoktur. Nitekim 'Akıllı düşman cahil dosttan daha hayırlıdır' denilmiştir."**  
> — *İmam Gazzâlî, Tehâfütü'l-Felâsife (Mukaddime)*

Aynı bölümde Gazzâlî, Hz. Peygamber'in *"Güneş ve ay Allah'ın ayetlerinden iki ayettir; hiçbir kimsenin ölümü veya yaşaması için tutulmazlar"* hadisinin fizikî tutulma açıklamasıyla çelişmediğini; vahyin amacının astronomik mekanizma öğretmek değil, varlığı **Allah'ın ayeti** olarak okutmak olduğunu belirtir. Bu ayrım, deponun [docs/06-kainat-ve-ilmi-isaretler.md](docs/06-kainat-ve-ilmi-isaretler.md) modülündeki tüm *işarî* okumaların temel sınırını çizer.

### *Mânâ-yı Harfî* ve *Mânâ-yı İsmî* Okuma Anahtarı

*Sözler — Otuzuncu Söz (Ene ve Zerre)* ve *Şuâlar — Yedinci Şuâ (Âyetü'l-Kübrâ)* çerçevesinde Kur'an'ın kâinatla kurduğu bağ iki temel bakış açısıyla açıklanır:

- ***Mânâ-yı İsmî* (Kendi Adına Okuma):** Tabiat varlıklarına yalnızca kendileri hesabına, sebep-sonuç zincirinin amaçsız birer parçası gibi bakmaktır. Bu okuma, olgusal mekanizmayı ölçse bile anlam ve gaye boyutunu örter.
- ***Mânâ-yı Harfî* (Sanatkârı Adına Okuma):** Kâinattaki her varlığı, düzeni ve yasayı (*âyât-ı tekvîniye*), bir kitabın harfleri gibi **kendi dışındaki Yaratıcısına ve Müellifine işaret eden birer ayet/mektup** olarak okumaktır. Kur'an (*âyât-ı tenzîliye*), bu kâinat mektubunun ezelî tercümesidir (`41:53`).

---

## Klasik ve Çağdaş *İ'câzü'l-Kur'ân* Araştırma Geleneği

*İ'câz* (Kur'an'ın benzerini getirme hususunda beşer gücünü âciz bırakması), Hicrî 3. yüzyıldan günümüze kadar kelam, dilbilim, edebiyat teorisi, fıkıh usulü ve tefsirin kesişim noktasında gelişmiş köklü bir araştırma alanıdır.

### A. *Sarfe* Teorisinden *Nazım* Teorisine (Hicrî 3.–10. Yüzyıllar)

Erken dönem kelam tartışmalarında Mu'tezile bilginlerinden Nazzâm'ın savunduğu ***sarfe* teorisi**, Kur'an'ın benzerinin getirilememesini metnin içsel üstünlüğünden ziyade "Allah'ın insanların niyet ve kudretini buna nazire yazmaktan alıkoymasına" bağlamıştı. Ana akım Eş'arî, Mâtürîdî ve dilbilim/edebiyat çevreleri bu açıklamaya üç temel yönden itiraz ederek *i'câzı* doğrudan **metnin kendi yapısal, dilsel, anlamsal, tarihî ve hukukî özelliklerinde** temellendirdi:

1. **Belagat ve Yapısal İtiraz:** Eğer Kur'an'ın metni olağan Arap kelamından farksız olsaydı, dil ve edebiyat ustalarının onun yüksek *nazım*, *îcâz* ve *cezalet*ini doğrudan tespit etmesi ve asırlarca açıklayabilmesi mümkün olmazdı.
2. ***Tahaddi* Bağlamı İtirazı:** `2:23-24`, `10:38`, `11:13` ve `17:88` gibi meydan okuma ayetleri, muhatapları *"akıl veya dil gücünüzün engellendiği"* bir şeye değil; bizzat ellerindeki dil ve edebiyat imkânlarıyla **benzeri bir sure üretmeye** davet etmiştir.
3. **Süreklilik ve Çok Katmanlılık İtirazı:** *Sarfe* yaklaşımı tek başına *câmi'iyet*, *şebabet* (tekrarın usandırmaması), *ihbar-ı gaybî* ve 23 yıllık *tenâsüb* ile toplumsal dönüşüm olgusunu açıklamakta yetersiz kalır.

| Dönem / Müellif | Başlıca Eser(ler) | İ'câz, Belagat veya Usul Yaklaşımı | Depodaki Karşılığı |
| :--- | :--- | :--- | :--- |
| **Rummânî** (ö. 384/994) | *en-Nüket fî İ'câzi'l-Kur'ân* | *İ'câz*ı belagat ekseninde yedi unsurla (*îcâz, teşbih, istiâre, fâsıla, tecânüs, mübâlağa, beyan*) derecelendirir; Kur'an'ı en yüksek mertebe sayar. | [docs/01](docs/01-belagat-ve-fesahat.md) |
| **Hattâbî** (ö. 388/998) | *Beyânü İ'câzi'l-Kur'ân* | Lafız seçimi, anlam açıklığı ve nazım uyumunun insan ruhu üzerinde doğurduğu eşsiz edebî/psikolojik tesire odaklanır. | [docs/01](docs/01-belagat-ve-fesahat.md) |
| **Bâkıllânî** (ö. 403/1013) | *İ'câzü'l-Kur'ân* | *İ'câz*ı tekil kelime veya seci/mecaz sanatlarına indirgemez; Kur'an'ın **şiir ve nesir kalıplarının dışındaki özgün nazmı** ile *ihbar-ı gaybî* boyutunu öne çıkarır. | [docs/01](docs/01-belagat-ve-fesahat.md) · [docs/03](docs/03-ihbar-i-gaybi.md) |
| **Abdülkâhir el-Cürcânî** (ö. 471/1078) | *Delâilü'l-İ'câz*, *Esrârü'l-Belâğa* | **Nazım Teorisi:** Belagat ve *i'câz* tek başına ses veya lügat değerinde değil; nahiv kurallarının ördüğü sözdizimi ve anlam ilişkilerinde (*takdim-tehir, hazf, fasıl-vasıl*) ortaya çıkar. | [docs/01](docs/01-belagat-ve-fesahat.md) · [klasik-belagat-notlari.md](kaynakca/klasik-belagat-notlari.md) |
| **İmam Gazzâlî** (ö. 505/1111) | *Tehâfütü'l-Felâsife* | Hesâbî/geometrik burhanla sabit doğa olgularının din adına inkâr edilmesine karşı epistemolojik sınır koyar. | [docs/00](docs/00-mahiyet-ve-tarif.md) · [docs/06](docs/06-kainat-ve-ilmi-isaretler.md) |
| **Zemahşerî** (ö. 538/1144) | *el-Keşşâf* | Cürcânî'nin nazım teorisini müstakil bir teori olmaktan çıkarıp tüm Kur'an ayetleri üzerinde sistematik tefsir pratiğine uygular. | [docs/01](docs/01-belagat-ve-fesahat.md) · [docs/02](docs/02-camiiyet-ve-hikmet.md) |
| **Kâdî Iyâz** (ö. 544/1149) | *eş-Şifâ* | *İhbar-ı gaybî* ve nübüvvet delillerini belagat mucizesiyle birlikte tarihî doğrulama katmanında işler. | [docs/03](docs/03-ihbar-i-gaybi.md) |
| **Fahreddin er-Râzî** (ö. 606/1209) | *Mefâtîhu'l-Gayb* | Gaybî haberler, münasebetü'l-âyât ve gökyüzü/tabiat ayetlerinde aklî tefekkür yöntemini geliştirir. | [docs/03](docs/03-ihbar-i-gaybi.md) · [docs/06](docs/06-kainat-ve-ilmi-isaretler.md) |
| **Sekkâkî** (ö. 626/1229) | *Miftâhu'l-Ulûm* | Belagat ilmini **Meânî, Beyân ve Bedî'** üçlü sistematiğinde akademik bir disipline dönüştürür; fesahat–belagat standartlarını formülleştirir. | [docs/01](docs/01-belagat-ve-fesahat.md) |
| **Hatîb el-Kazvînî** (ö. 739/1338) | *Telhîsü'l-Miftâh*, *el-Îzâh* | Sekkâkî'nin sistemini sadeleştirip klasik medrese geleneğinin temel belagat ders metni hâline getirir. | [klasik-belagat-notlari.md](kaynakca/klasik-belagat-notlari.md) |
| **Şâtıbî** (ö. 790/1388) | *el-Muvâfakât* | *Makâsıdü'ş-şerîa* (dinin, nefsin, aklın, neslin ve malın korunması) çerçevesini Kur'anî medeniyet ve hüküm bütünlüğüne bağlar. | [docs/00](docs/00-mahiyet-ve-tarif.md) · [docs/05](docs/05-terbiye-ve-medeniyet.md) |
| **Zerkeşî** (ö. 794/1392) | *el-Burhân fî Ulûmi'l-Kur'ân* | Kur'an ilimleri, sureler arası münasebet ve metnin tükenmeyen anlam derinliğini (*şebabet*) derler. | [docs/04](docs/04-sebabet-ve-tazelik.md) |
| **Suyûtî** (ö. 911/1505) | *el-İtkân fî Ulûmi'l-Kur'ân* | Klasik *ulûmü'l-Kur'ân* ve *i'câz* birikimini ansiklopedik ölçüde sistemleştirir. | [docs/04](docs/04-sebabet-ve-tazelik.md) |

#### Klasik Belagatın Üç Kolu (*Sekkâkî* ve *Kazvînî* Sistematiği)

*Miftâhu'l-Ulûm* ve *Telhîsü'l-Miftâh* geleneğinde Kur'an'ın dilsel *i'câz*ı üç disiplin altında incelenir:

| Disiplin | Ana İnceleme Alanı | Temel Araç ve Kavramlar | Depodaki Uygulama |
| :--- | :--- | :--- | :--- |
| **Meânî** | Cümlenin *muktezâ-yı hâle* (muhatap, bağlam ve maksada) uygun kurulması | *Takdim–tehir*, *hazf*, *fasıl–vasıl*, *îcâz*, *îtnâb*, *müsâvât* | `1:1-7` ve `2:3` nazım analizleri ([docs/01](docs/01-belagat-ve-fesahat.md)) |
| **Beyân** | Aynı mananın farklı açıklık ve tasvir düzeyleriyle ifade edilmesi | *Teşbih*, *istiâre*, *mecâz*, *kinâye*, temsil dili | Ekmek/temel gıda ve *kâinat kitabı* temsilleri ([docs/00](docs/00-mahiyet-ve-tarif.md) · [docs/04](docs/04-sebabet-ve-tazelik.md)) |
| **Bedî'** | Manayı güzelleştiren ve lafzî ahengi güçlendiren sanatlar | *Fâsıla*, *tecânüs*, *mesânî* uyumu, *cezalet–selâset* dengesi | Amaç değil manaya hizmet eden ahenk ([docs/01](docs/01-belagat-ve-fesahat.md)) |

### B. 20. Yüzyıl *İ'câz*, Sure Bütünlüğü ve Semantik Araştırmaları

20. yüzyılda klasik belagat mirası; modern mantık, edebî estetik, makro metin bütünlüğü ve yapısal semantik yöntemleriyle yeniden okundu:

- **Bediüzzaman Said Nursî (1877–1960) — *İşârâtü'l-İ'câz* ve *Yirmi Beşinci Söz*:**
  Cürcânî'nin nazım anlayışını *İşârâtü'l-İ'câz*'da harf–kelime–cümle–ayet–sure geçişlerine mikro düzeyde uygularken; *25. Söz*'de **kırk vecih** üzerinden *i'câzı* dil ve belagatın ötesine taşıyıp *câmi'iyet*, *şebabet*, *ihbar-ı gaybî*, *terbiye* ve *mânâ-yı harfî* eksenleriyle bütüncül bir ispat sistemine bağlar.
- **Mustafa Sâdık er-Râfiî (ö. 1937) — *İ'câzü'l-Kur'ân ve'l-Belâgatü'n-Nebeviyye*:**
  Arap dilinin ses, ritim ve kelime mimarisi üzerinden estetik bir savunu geliştirir; Kur'an üslubunun hem beşerî edebî türlerden (şiir, sec‘, kehanet) hem de hadis belagatından (*Belâgatü'n-Nebeviyye*) yapısal olarak ayrılan benzersiz sınırlarını gösterir.
- **Muhammed Abdullah Draz (ö. 1958) — *en-Nebeü'l-Azîm* (*En Mühim Mesaj: Kur'an*):**
  Önceki çalışmalar çoğunlukla münferit ayet ve cümlelere odaklanırken Draz, **makro düzeyde sure bütünlüğüne (*vahdetü's-sûre*)** dikkat çeker. Ona göre bir sure, dağınık öğütler toplamı değil; her bölümü kubbedeki kilit taşı gibi tek bir ana tema etrafında örülmüş mimari bir bütündür.
- **Toshihiko Izutsu (1914–1993) — *God and Man in the Quran: Semantics of the Quranic Weltanschauung* (1964):**
  Kur'an'ı klasik kelam yerine **yapısal semantik** yöntemiyle inceler. Kelimelerin sözlük düzeyindeki ***temel anlamı* (*basic meaning*)** ile bir kavramsal ağ içinde kazandığı ***bağıntısal anlamını* (*relational meaning*)** ayırır. Örneğin *takvâ* kelimesi Câhiliye Arapçasındaki "fiziksel/kabilevî tehdide karşı kendini koruma" anlamından, Kur'anî semantik *Gestalt* içinde "Allah bilinci ve ahlaki sorumluluk" eksenine taşınır. Izutsu bu semantik evreni dört eksende haritalar:
  1. **Ontolojik İlişki:** *Hâlık* (Yaratıcı) ile *mahlûk* (yaratılmış) arasındaki mutlak asimetri.
  2. **İletişimsel İlişki:** Dilsel vahiy (*kitâb/vahiy*) ve dilsel olmayan işaretler (*âyât*) üzerinden kurulan diyalog.
  3. ***Rabb–Abd* İlişkisi:** Kabile sadakatinin (*asabiyet*) yerini evrensel *Rabb*'e bağlanan özgürleştirici kulluğun alması.
  4. **Ahlaki/Cezai İlişki:** *Rahmet–gazap*, *iman–küfür*, *adl–zulm* eksenlerinde insanın ilâhî hitaba verdiği karşılık.

#### 20. Yüzyıl Yaklaşımlarının Karşılaştırmalı Tablosu

| Araştırmacı | Analiz Birimi | Merkezî Kavram | Yöntem | Depodaki Karşılık |
| :--- | :--- | :--- | :--- | :--- |
| **Bediüzzaman Said Nursî** | Harf–ayet geçişinden kâinat–tarih bütünlüğüne | *Kırk vecih*, *câmi'iyet*, *mânâ-yı harfî* | Mikro nazım + çok katmanlı ispat ve *muvazene* | [docs/00](docs/00-mahiyet-ve-tarif.md) – [docs/06](docs/06-kainat-ve-ilmi-isaretler.md) |
| **Mustafa Sâdık er-Râfiî** | Ses, ritim, fâsıla ve üslup dokusu | *Belâgatü'l-Kur'ân* vs. *Belâgatü'n-Nebeviyye* | Edebî-estetik ve karşılaştırmalı üslup tahlili | [docs/01](docs/01-belagat-ve-fesahat.md) |
| **Muhammed Abdullah Draz** | Tüm surenin mimari örgüsü | *Vahdetü's-sûre* (sure bütünlüğü) | Makro-yapısal ve tematik bütünlük analizi | [docs/01](docs/01-belagat-ve-fesahat.md) · [docs/02](docs/02-camiiyet-ve-hikmet.md) |
| **Toshihiko Izutsu** | Kavramsal ağ ve anahtar terimler | *Basic* vs. *relational meaning*, *Weltanschauung* | Yapısal semantik ve tarihî-kavramsal alan haritalama | [docs/02](docs/02-camiiyet-ve-hikmet.md) · [docs/05](docs/05-terbiye-ve-medeniyet.md) |

### C. Tarihsel ve Metodolojik Gelişim Şeması

```mermaid
flowchart LR
    A["Erken Dönem Tartışmalar\n(Sarfe Teorisi vs. İçsel İ'câz)"] --> B["Kurucu Risaleler\n(Rummânî · Hattâbî · Bâkıllânî)"]
    B --> C["Nazım Teorisi\n(Cürcânî: Delâilü'l-İ'câz)"]
    C --> D["Tefsir ve Sistematik Belagat\n(Zemahşerî · Sekkâkî · Kazvînî)"]
    D --> E["20. Yüzyıl Sentezi\n(Bediüzzaman: İşârâtü'l-İ'câz & 25. Söz)"]
    D --> F["Edebî Estetik & Bütünlük\n(Râfiî · Draz: Vahdetü's-Sûre)"]
    D --> G["Yapısal Semantik\n(Izutsu: God and Man in the Quran)"]
```

---

## Yirmi Beşinci Söz Mimari Haritası, Kırk Vecih ve *Makâsıd-ı Erbaa*

### A. Üç Şuâ ve Depo Dokümantasyon Omurgası

*Yirmi Beşinci Söz* (Mucizat-ı Kur'aniye Risalesi), Kur'an'ın *i'câz*ını tek bir argümana dayandırmak yerine **üç ana şuâ ve alt şuleler altında kırk ayrı vecihle** ispat eder. Müellif eserin başında aslında beş şule yazmayı niyet ettiğini, ancak telif şartlarının darlığı sebebiyle *Birinci Şule*'yi en ayrıntılı biçimde işleyip diğer bölümleri icmâlen/özetle tamamladığını kaydeder (*25. Söz, Mukaddime ve Şule takdimleri*).

| Katman | Odak | Temel Soru / İddia | Hedef Dosya |
| :--- | :--- | :--- | :--- |
| **Birinci Şuâ** | Kur'an'ın Mahiyeti ve Tarifi | Kâinat kitabının tercümesi olarak Kur'an'ın konumu nedir? | [docs/00-mahiyet-ve-tarif.md](docs/00-mahiyet-ve-tarif.md) |
| **İkinci Şuâ** | Kur'an'ın Esrarı ve Hikmetleri | Varlık, kader, insan ve ahiret dengesi nasıl kurulur? | [docs/02-camiiyet-ve-hikmet.md](docs/02-camiiyet-ve-hikmet.md) |
| **Üçüncü Şuâ** | İ'caz-ı Manevî ve Kelamî Deliller | Kelam, nazım, belagat ve *i'câz* hangi katmanlarda tezahür eder? | [docs/01-belagat-ve-fesahat.md](docs/01-belagat-ve-fesahat.md) |
| **Tamamlayıcı Modüller** | Tarih, Gayb, Terbiye ve Kâinat | Nübüvvet tasdiki, toplum dönüşümü ve *işarât* nasıl okunur? | [docs/03](docs/03-ihbar-i-gaybi.md) · [04](docs/04-sebabet-ve-tazelik.md) · [05](docs/05-terbiye-ve-medeniyet.md) · [06](docs/06-kainat-ve-ilmi-isaretler.md) |

### B. *25. Söz*'ün Şuleler/Nurlar Mimarisi ve Kırk Vecih Çerçevesi

*Kırk vecih* yaklaşımının temel hikmeti şudur: Her insan tabakası (sıradan bir dinleyici, edib ve belagatçı, tarihçi, hukukçu, kelamcı, sûfî veya modern bilim insanı) aynı metinde kendi idrak ölçüsüne göre bir *i'câz* penceresi bulur. *25. Söz*'ün ana bölümleri depodaki modüllerle şöyle eşleşir:

```mermaid
flowchart TD
    M["25. Söz: Mucizat-ı Kur'aniye Risalesi"] --> S1["Birinci Şuâ (Mahiyet ve Yedi Katmanlı Tarif)"]
    M --> S2["İkinci Şuâ (Esrar, Hikmet ve Câmi'iyet)"]
    M --> S3["Üçüncü Şuâ (İ'caz-ı Manevî ve Kırk Vecih)"]
    S1 --> D0["docs/00-mahiyet-ve-tarif.md"]
    S2 --> D2["docs/02-camiiyet-ve-hikmet.md"]
    S3 --> SH1["Birinci Şule (Nazım, Belagat, Fesahat, Üslup)"]
    S3 --> SH2["İkinci Şule / Üçüncü Nur (İhbar-ı Gaybî)"]
    S3 --> SH3["Üçüncü Şule (Şebabet, Tazelik ve Terbiye)"]
    SH1 --> D1["docs/01-belagat-ve-fesahat.md"]
    SH2 --> D3["docs/03-ihbar-i-gaybi.md"]
    SH3 --> D4["docs/04-sebabet-ve-tazelik.md"]
    SH3 --> D5["docs/05-terbiye-ve-medeniyet.md"]
    S1 --> D6["docs/06-kainat-ve-ilmi-isaretler.md (20. Söz ve 30. Söz ile)"]
```

#### *Kırk Vecih* ve Muhatap Tabakaları (*Tenezzülât-ı İlâhiye*)

Kur'an'ın tek bir sabit metinle asırlar boyunca farklı birikim ve beklentilere sahip tabakalara eşzamanlı hitap etmesi, *25. Söz*'de çok yönlü *i'câz*ın temel göstergelerinden biridir:

| Muhatap Tabakası | Aradığı / Öne Çıkardığı Boyut | Depodaki İlgili Modül ve Eksen |
| :--- | :--- | :--- |
| **Avam / Sade Muhatap** | Açık hidayet, anlaşılır temsil, kolay ezberlenebilirlik (`54:17`) | [docs/02](docs/02-camiiyet-ve-hikmet.md) · [docs/04](docs/04-sebabet-ve-tazelik.md) |
| **Edibler ve Belagatçılar** | *Nazm*, *cezalet–selâset*, *îcâz–îtnâb* ve *tahaddi* | [docs/01](docs/01-belagat-ve-fesahat.md) |
| **Hukukçular / Fakihler** | *Emanet*, *adalet*, *şûra*, *tedricilik* ve *makâsıdü'ş-şerîa* | [docs/05](docs/05-terbiye-ve-medeniyet.md) |
| **Kelamcılar ve Filozoflar** | *Tevhid, nübüvvet, haşir*, kader ve *mânâ-yı harfî* muhakemesi | [docs/00](docs/00-mahiyet-ve-tarif.md) · [docs/02](docs/02-camiiyet-ve-hikmet.md) |
| **Sûfîler ve Kalp Ehli** | Tekrar-ı tilavette huzur (*mesânî*), tezkiye ve teselli (*25. Lem'a*) | [docs/02](docs/02-camiiyet-ve-hikmet.md) · [docs/04](docs/04-sebabet-ve-tazelik.md) |
| **Tarihçiler ve Toplum Bilimciler** | *İhbar-ı gaybî* kronolojisi ve Câhiliye dönüşüm hızı (*19. Mektup*) | [docs/03](docs/03-ihbar-i-gaybi.md) · [docs/05](docs/05-terbiye-ve-medeniyet.md) |
| **Tabiat / Bilim Araştırmacıları** | *Âyât-ı tekvîniye* ile çelişmeyen *işarî* dil ve teknik ufuklar (*20. Söz*) | [docs/06](docs/06-kainat-ve-ilmi-isaretler.md) |

### C. *İşârâtü'l-İ'câz*: "Hikmet ile Beşer Muhaveresi" ve *Makâsıd-ı Erbaa*

Bediüzzaman Said Nursî, ilk telif eseri olan *İşârâtü'l-İ'câz*'ın mukaddimesinde Kur'an'ın bütün sure ve ayetlerinde gözettiği **dört ana maksadı (*Makâsıd-ı Erbaa*)** insanlığın varoluşsal soruları üzerinden kurguladığı edebî bir muhavereyle açıklar. Kâinatın insan kafilesine yönelttiği dört temel soru ve Kur'anî karşılıkları şöyledir:

| Hikmetin İnsana Sorusu | Ana Maksat (*Makâsıd-ı Erbaa*) | Kur'anî Cevap ve İşlev |
| :--- | :--- | :--- |
| *"Nereden geliyorsunuz?"* | **Tevhid** | Sultan-ı Ezelî'nin kudretiyle yokluktan varlık âlemine; Yaratıcı'nın birliği ve esmâ/sıfatları. |
| *"Nereye gidiyorsunuz?"* | **Haşir** | Yeniden diriliş, hesap ve ebedî saadet (*ahiret*) ufkuna doğru yolculuk. |
| *"Bu dünyada işiniz nedir?"* | **İbadet ve Adalet** | Kulluk vazifesiyle istidatların inkişafı ve şeriat/ahlak ekseninde toplumsal adaletin tesisi. |
| *"Sultanınız / rehberiniz kimdir?"* | **Nübüvvet** | Ezelî Sultan'ın fermanını tebliğ eden peygamberler ve vahiy rehberliği. |

> **Not:** *İşârâtü'l-İ'câz*'ın Arapça aslında dört esas genellikle *Tevhid, Nübüvvet, Haşir ve Adalet* şeklinde zikredilir; Türkçe tercüme ve şerhlerde ilâhî adaletin bireysel ve toplumsal kullukla ayrılmazlığını göstermek üzere *"Adalet ile İbadet"* biçiminde birlikte ifade edilir.

---

## Yedi Ana Delil Modülünün Derinlemesine Özeti

Aşağıdaki kartlar, `docs/` dizinindeki her modülün ana sorusunu, çekirdek argümanlarını, birincil külliyat dayanağını, referans ayetlerini ve metodolojik sınırını özetler.

### 00 — [Kur'an'ın Mahiyeti ve Tarifi](docs/00-mahiyet-ve-tarif.md)
- **Ana Soru:** Kur'an-ı Kerim mahiyeti itibarıyla nedir; kâinat, insan ve İlâhî hitap arasındaki konumu nasıl tanımlanır?
- **Öne Çıkan Eksenler:** *25. Söz (Birinci Şuâ)*'daki **yedi katmanlı mahiyet tarifi** (*kâinat kitabının ezelî tercümesi, âyât-ı tekviniyenin ebedî mütercimi, gayb-şehadet hitap hazinesi, rububiyetin tezahür noktası, ezelî inayet iltifatı, Arş-ı A'zam'dan lütuf ve hidayet, mânevî şems*) ile *İşârâtü'l-İ'câz*'daki *Makâsıd-ı Erbaa*.
- **Külliyat Dayanağı:** *25. Söz* (Birinci Şuâ, Mukaddime) · *İşârâtü'l-İ'câz* (Mukaddime) · *19. Söz* (Reşhalar).
- **Kur'an Referansları (`6` atıf):** `2:2`, `16:89`, `17:9`, `25:1`, `41:53`, `42:52`.
- **Kilit Muvazene:** *Yalnızca 7. yüzyıl kültür ürünü* okuma vs. *kitab-ı kebir-i kâinat ile aynı Müellif'in iki dili* tarifi.
- **Kilit Kavramlar:** *âyât-ı tekvîniye*, *âyât-ı tenzîliye*, *furkân*, *tibyân*, *makâsıd-ı erbaa*.
- **Metodolojik Sınır:** Kâinat kitabıyla paralellik kurulurken *Hidayet vs. Fen* ilkesi gözetilir; Kur'an'ın bir doğa bilimleri ders kitabı değil, hidayet ve anlam haritası olduğu vurgulanır.

### 01 — [Belagat ve Fesahat](docs/01-belagat-ve-fesahat.md)
- **Ana Soru:** Kur'an'ın lafız, cümle düzeni (*nazım*) ve üslup bütünlüğü neden beşer taklidine kapalı bir *i'câz* mertebesi taşır?
- **Öne Çıkan Eksenler:** *Fesahat* vs. *belagat* (*muktezâ-yı hâl* uyumu), *cezalet* ve *selâset*, *îcâz* ve *îtnâb* dengesi, üslup çeşitliliği, **5 aşamalı *tahaddi* matrisi**, 23 yıllık nüzulde iç tutarlılık (*intizam*) ve *İşârâtü'l-İ'câz* mikro-nazım tahlilleri (`1:1-7`, `2:3`).
- **Külliyat Dayanağı:** *25. Söz* (Birinci Şule ve Üçüncü Şuâ) · *İşârâtü'l-İ'câz* (Fâtiha ve Bakara tahlilleri).
- **Kur'an Referansları (`8` atıf):** `1:1-7`, `2:3`, `2:23-24`, `4:82`, `10:38`, `11:13`, `17:88`, `52:33-34`.
- **Kilit Muvazene:** *Şairden şaire dalgalanan ve tekellüf taşıyan beşer belagatı* vs. *23 yılda kesintisiz tenâsüb ve manaya tam hizmet eden lafız*.
- **Kilit Kavramlar:** *nazm*, *fesahat*, *belagat*, *îcâz*, *îtnâb*, *cezalet*, *selâset*, *tahaddi*, *muktezâ-yı hâl*.
- **Metodolojik Sınır:** Arapça bilmeyen okuyucular için çeviri üzerinden öznel "edebî güzellik" iddiası yerine; yapısal nazım analizi, *tahaddi* bağlamı ve 23 yıllık tutarlılık esas alınır.

### 02 — [Câmi'iyet ve Hikmet](docs/02-camiiyet-ve-hikmet.md)
- **Ana Soru:** Tek bir metin, nasıl olur da hem ümmî/sade bir muhataba hem de filozoflara, fakihlere, kelamcılara ve sûfîlere aynı anda hitap edebilir?
- **Öne Çıkan Eksenler:** **Altı katmanlı *câmi'iyet*** (*lafız, mana, ilim, mebâhis, üslup ve muhatap tabakaları*), *tenezzülât-ı İlâhiye*, varlık–kader–insan–ahiret dengesi ve *12. Söz*'deki Kur'an hikmeti vs. maddeci felsefe hikmeti mukayesesi.
- **Külliyat Dayanağı:** *25. Söz* (İkinci Şuâ) · *12. Söz* (1–3. Esas) · *25. Lem'a* · *10. Söz* · *26. Söz*.
- **Kur'an Referansları (`6` atıf):** `6:59`, `16:89`, `31:27`, `39:23`, `57:3-4`, `67:2-3`.
- **Kilit Muvazene:** *Kuvvet, menfaat ve cidâl eksenli felsefe hikmeti* vs. *hak, fazilet ve teâvün eksenli Kur'an hikmeti*.
- **Kilit Kavramlar:** *câmi'iyet*, *tenezzülât-ı İlâhiye*, *tibyân*, *vücûh ve nezâir*, *mesânî*.
- **Metodolojik Sınır:** *Câmi'iyet*, her modern ansiklopedik veya teknik detayın lafzan yazıldığı anlamına değil; temel asılların ve hidayet prensiplerinin çekirdek düzeyde kapsanmasına işaret eder.

### 03 — [İhbar-ı Gaybî (Gaybî Haberler)](docs/03-ihbar-i-gaybi.md)
- **Ana Soru:** Kur'an'ın geçmiş kavimlere, yakın ve uzak geleceğe dair verdiği haberler nasıl bir doğrulama disipliniyle incelenmelidir?
- **Öne Çıkan Eksenler:** Üç gayb kategorisi (**ihbarât-ı maziye**, **ihbarât-ı istikbaliye**, **hakâik-i İlâhiye ve ahiret**); Rûm zaferi (`30:2-4`), Hudeybiye sonrası fetih (`48:27`), *hıfz-ı Kur'an* (`15:9`), *ismet* (`5:67`), *istihlâf* (`24:55`) ve Ebû Leheb meydan okuması (`111:1-5`).
- **Külliyat Dayanağı:** *25. Söz* (İkinci Şule — Üçüncü Nur) · *19. Mektup* · *Sikke-i Tasdik-i Gaybî*.
- **Kur'an Referansları (`9` atıf):** `3:44`, `5:67`, `11:49`, `12:102`, `15:9`, `24:55`, `30:2-4`, `48:27`, `111:1-5`.
- **Kilit Muvazene:** *Zaman sınırı belirsiz ve çift anlamlı kâhinlik* vs. *ölçülebilir aralıklı ve açıkça yanlışlanabilir ihbar*.
- **Kilit Kavramlar:** *ihbar-ı gaybî*, *bid'a sinîn*, *hıfz-ı Kur'an*, *ismet*, *istihlâf*, *yanlışlanabilirlik*.
- **Metodolojik Sınır:** Açık lafzî ve tarihî olarak sınanabilir haberler merkeze alınır; ihtilaflı ebced/cifrî veya hususi *işarî* yorumlar doğrudan itikadî zorunluluk statüsünde sunulmaz.

### 04 — [Şebabet ve Tazelik](docs/04-sebabet-ve-tazelik.md)
- **Ana Soru:** On dört asır önce indirilmiş ve tek bir harfi değiştirilmemiş bir metin, nasıl olur da çağlar değiştikçe yıpranmaz, tekrar okundukça usandırmaz ve her yeni asrın sorularına taze karşılıklar üretir?
- **Öne Çıkan Eksenler:** **Ekmek ve temel gıda temsili** (*kût-ı rûhî* olarak tekrar-ı tilavette usandırmama), *"Zaman ihtiyarladıkça Kur'an gençleşiyor"* ilkesi, tevatürle sabit metin bütünlüğü ve sabit ilkelerle toplumsal yenilenme (*meşveret, adalet, ilim, ittihad*).
- **Külliyat Dayanağı:** *25. Söz* (Üçüncü Şule) · *Mektubat — Hakikat Çekirdekleri* (Cümle No: 79) · *Münazarat* · *Hutbe-i Şamiye*.
- **Kur'an Referansları (`5` atıf):** `15:9`, `18:109`, `39:23`, `41:41-42`, `54:17`.
- **Kilit Muvazene:** *Güncel kalmak için sürekli tadilat isteyen beşerî metin* vs. *tek harfi değişmeden yeni anlam tabakaları üreten sabit hitap*.
- **Kilit Kavramlar:** *şebabet*, *tekrar-ı tilavet*, *tevatür*, *mesânî*, *kût-ı rûhî*, *metin sabitliği*.
- **Metodolojik Sınır:** *Tazelik* ve yeniden okuma kapasitesi, açık ve kesin hükümlerin (*muhkemât*) çağın modalarına göre eğilip bükülmesi anlamına gelen bir rölativizm değildir.

### 05 — [Terbiye ve Medeniyet](docs/05-terbiye-ve-medeniyet.md)
- **Ana Soru:** Dağınık, kan davalarıyla parçalanmış ve köklü kötü alışkanlıklara saplanmış bir toplum, yalnızca yirmi üç yıl içinde nasıl evrensel hukuk, adalet ve ahlak üreten bir medeniyet çekirdeğine dönüştü?
- **Öne Çıkan Eksenler:** Dört aşamalı *tedricilik* (içki yasağı modeli), *emanet* ve *tarafsız adalet*, *şûra*, *kardeşlik*, *takva eşitliği*, *19. Mektup* toplumsal dönüşüm kıyaslaması ve *Hutbe-i Şamiye* ilkeleri (*sıdk, ümit, muhabbet, meşveret*).
- **Külliyat Dayanağı:** *19. Mektup* · *25. Söz* (Üçüncü Şule) · *12. Söz* (Üçüncü Esas) · *Hutbe-i Şamiye*.
- **Kur'an Referansları (`12` atıf):** `2:219`, `3:103`, `3:110`, `4:43`, `4:58`, `4:135`, `5:8`, `5:90-91`, `16:67`, `16:90`, `42:38`, `49:13`.
- **Kilit Muvazene:** *Dıştan zorlama ve çıkar/ırk ittifakına dayalı model* vs. *vicdan, ikna, tedricilik, emanet ve takva eşitliği*.
- **Kilit Kavramlar:** *tedricilik*, *terbiye*, *tezkiye*, *şûra*, *emanet*, *adalet-i mahza*, *takva*, *makâsıdü'ş-şerîa*.
- **Metodolojik Sınır:** Kur'an'ın ortaya koyduğu **ideal norm** ile Müslüman devlet ve toplumların sonraki **tarihî gerçekliği** (başarıları ve hataları) birbirinden titizlikle ayrılır.

### 06 — [Kâinat ve İlmî İşaretler](docs/06-kainat-ve-ilmi-isaretler.md)
- **Ana Soru:** Kur'an'ın gökyüzü, yeryüzü, canlılık ve insan yapısına dair ifadeleri; zorlama bilimsel eşleştirmelere (*konkordizm*) düşmeden nasıl doğru ve disiplinli biçimde okunmalıdır?
- **Öne Çıkan Eksenler:** *20. Söz (İkinci Makam)* peygamber mucizelerinin insanlığın teknik ilerleyişine *nihayet hudutlar* çizmesi (`34:10-12`), *mânâ-yı harfî* vs. *mânâ-yı ismî*, sabit gözlemsel gerçekliklerle uyumlu *icmalî* ve *işarî* dil ve hatalı konkordizm tablosu.
- **Külliyat Dayanağı:** *20. Söz* (İkinci Makam) · *25. Söz* · *30. Söz* (Ene ve Zerre) · *7. Şuâ* (Âyetü'l-Kübrâ).
- **Kur'an Referansları (`8` atıf):** `21:30`, `21:33`, `23:12-14`, `34:10-12`, `36:38-40`, `41:53`, `51:47`, `67:3-4`.
- **Kilit Muvazene:** *Ayeti geçici bilimsel teoriye bağlayan hatalı konkordizm* vs. *sabit gözlem ve klasik semantiği gözeten işarî okuma*.
- **Kilit Kavramlar:** *âyât-ı tekvîniye*, *tefsir-i ilmî*, *konkordizm*, *mânâ-yı harfî*, *retk/fetk*, *felek*, *nihayet hudut*.
- **Metodolojik Sınır:** `21:30`, `23:12-14`, `36:38-40` ve `51:47` gibi ayetler kesin bir bilimsel teori ispatı olarak değil, *işarî/icmalî* dilin çağlar boyu çelişmeden yeni ufuklarla uyumlu kalabilme gücü bağlamında okunur.

---

## Seçilmiş Kaynaklı Alıntılar ve Vaka İncelemeleri Antolojisi

Aşağıdaki antoloji, deponun dördüncü epistemolojik ilkesine (*Şerh ve Metin Ayrımı*) uyarak **Kur'an referansı**, **vaka incelemeleri**, **Risale-i Nur metni/özeti** ve **akademik/tarihsel perspektifi** ayrı alt başlıklar altında sunar.

### A. Kur'an-ı Kerim Eksen Ayetleri

| Sure:Ayet | Sure Adı | Eksen | Kısa Meal Özeti | İlgili Modül |
| :--- | :--- | :--- | :--- | :--- |
| `1:1-7` | Fâtiha | Nazım ve Özet | Hamd, rububiyet, rahmet, hesap günü, ubudiyet ve hidayet talebinin yedi ayetlik yoğun örgüsü. | [docs/01](docs/01-belagat-ve-fesahat.md) |
| `2:23-24` | Bakara | *Tahaddi* (Meydan Okuma) | Şüphe edenlerin **benzeri tek bir sure** getirmeye çağrılması ve bunu yapamayacaklarının ilanı. | [docs/01](docs/01-belagat-ve-fesahat.md) |
| `4:82` | Nisâ | İç Tutarlılık (*İntizam*) | Kur'an Allah'tan başkasından olsaydı içinde birçok çelişki (*ihtilâf*) bulunurdu. | [docs/01](docs/01-belagat-ve-fesahat.md) |
| `6:59` | En'âm | Kuşatıcılık | Yaş ve kuru ne varsa hepsinin apaçık bir kitapta (*kitâb-ı mübîn*) oluşu. | [docs/02](docs/02-camiiyet-ve-hikmet.md) |
| `15:9` | Hicr | *Hıfz-ı Kur'an* | Zikri indiren ve onu mutlaka koruyacak olanın Allah olduğu teminatı. | [docs/03](docs/03-ihbar-i-gaybi.md) · [docs/04](docs/04-sebabet-ve-tazelik.md) |
| `16:89` | Nahl | *Tibyân* / *Câmi'iyet* | Kitabın her şeyi açıklayan, müminler için hidayet, rahmet ve müjde olarak indirilmesi. | [docs/00](docs/00-mahiyet-ve-tarif.md) · [docs/02](docs/02-camiiyet-ve-hikmet.md) |
| `17:88` | İsrâ | Küllî *Tahaddi* | Tüm insanlar ve cinler toplansa bile Kur'an'ın benzerini getiremeyeceği beyanı. | [docs/01](docs/01-belagat-ve-fesahat.md) |
| `30:2-4` | Rûm | Tarihî *İhbar-ı Gaybî* | Yenilen Bizans'ın (*Rûm*) birkaç yıl içinde (*bid'a sinîn*: 3–9 yıl) galip geleceği haberi. | [docs/03](docs/03-ihbar-i-gaybi.md) |
| `41:53` | Fussilet | Âfak–Enfüs Paralelliği | Dış dünyada (*âfak*) ve insanın kendi nefsinde (*enfüs*) ayetlerin gösterilmesi. | [docs/00](docs/00-mahiyet-ve-tarif.md) · [docs/06](docs/06-kainat-ve-ilmi-isaretler.md) |
| `49:13` | Hucurât | Eşitlik ve Takva | Kavimlerin tanışma gayesi taşıması; üstünlüğün yalnızca *takva*da oluşu. | [docs/05](docs/05-terbiye-ve-medeniyet.md) |

#### Vaka İncelemesi 1: Rûm Suresi (`30:2-4`) ve *Bid'a Sinîn* Kronolojisi

*İhbar-ı gaybî* delillerinde en sık incelenen tarihî sınama örneklerinden biri **Rûm Suresi'nin 2–4. ayetleridir** (*"Rûmlar yakın bir yerde yenilgiye uğradılar; fakat bu yenilgilerinden sonra birkaç yıl içinde galip gelecekler..."*). Tarihî bağlam ve Arapça zaman ifadesi şöyle örtüşür:

1. **614 — Kudüs'ün Düşüşü:** Zerdüştî Sâsânîler Suriye'yi ele geçirip 614'te Kudüs'ü zapt etti; Hristiyanlarca kutsal sayılan *"Gerçek Haç"* İran'a götürüldü. Doğu Roma (Bizans) siyasî ve askerî olarak çöküşün eşiğindeydi.
2. **610–622 — Herakleios'un Toparlanışı:** 610'da tahta çıkan İmparator Herakleios, devlet ve ordu reformlarını tamamlayarak 622'den itibaren Sâsânîlere karşı stratejik karşı taarruzlara başladı.
3. **627 — Ninova Muharebesi:** Bizans ordusu Ninova'da Sâsânî ana kuvvetlerini kesin yenilgiye uğrattı; Sâsânî Hükümdarı II. Hüsrev tahttan indirildi ve savaşın seyri tamamen tersine döndü.
4. ***"Fî bid'i sinîn"* (فِي بِضْعِ سِنِينَ) Dilbilimsel Sınırı:** Arap lügatinde *bid'a* kelimesi **3 ile 9 arasındaki** sayıları ifade eder. 614–615 yenilgisinin ardından Mekke'de inen ayetin yaklaşık 7–9 yıl sonraki tarihî kırılmayla (622–627 süreci) örtüşmesi, klasik tefsir ve hadis kaynaklarında (ör. Tirmizî, *Tefsîr*, 30'da aktarılan Hz. Ebû Bekir rivayeti) açıkça tartışılmıştır. Ayrıntılar: [docs/03-ihbar-i-gaybi.md](docs/03-ihbar-i-gaybi.md).

#### Vaka İncelemesi 2: Aşamalı *Tahaddi* (Meydan Okuma) Protokolü

Kur'an'daki meydan okuma ayetleri, kapsamı kademe kademe daraltarak itirazı en düşük ölçekte bile sınayan tutarlı bir retorik dizi oluşturur:

| Aşama | Sure:Ayet | Sure | İstenen Benzerlik Kapsamı | Retorik İşlev |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `52:33-34` | Tûr | Benzeri bir söz (*hadîs*) | İlk itirazı ("uydurdu") doğrudan sınama |
| 2 | `17:88` | İsrâ | Tüm Kur'an'ın benzeri | İns ve cinnin ortak aczini beyan |
| 3 | `11:13` | Hûd | Benzeri **on sure** | Kapsamı daraltıp iddiayı kolaylaştırma |
| 4 | `10:38` | Yûnus | Benzeri **bir sure** | En düşük ölçekte meydan okuma |
| 5 | `2:23-24` | Bakara | **Tek bir sure** ve tüm yardımcıların çağrılması | Kesin ve ebedî meydan okuma |

Ayrıntılı analiz: [docs/01-belagat-ve-fesahat.md](docs/01-belagat-ve-fesahat.md).

#### Vaka İncelemesi 3: Mikro-Nazım Tahlili — Fâtiha (`1:1-7`) ve Bakara (`2:3`)

*İşârâtü'l-İ'câz*'da Cürcânî'nin nazım teorisi doğrudan cümle içi sıralama ve geçiş mantığı üzerinde gösterilir:

- **Fâtiha `1:1-7`:** `Hamd` → `Rabbü'l-âlemîn` (evrenin terbiyesi) → `er-Rahmânirrahîm` (merhamet ve şefkat) → `Mâliki yevmiddîn` (adalet ve hesap günü) sıralaması, okuyucuyu kâinat tasavvurundan doğrudan `İyyâke na'budu` (kulluk ve hitap) mertebesine taşır.
- **Bakara `2:3`:** Gayba iman (kalp ve akıl katmanı) → namazın ikamesi (bedenî ve ruhî kulluk) → infak (toplumsal ve malî adalet) dizilimi, insanın üç temel ilişki alanını tek bir ayetin organik dokusu içinde birleştirir.

#### Vaka İncelemesi 4: Dört Aşamalı *Tedricilik* Modeli — İçki Yasağı

Köklü bir toplumsal alışkanlığı sert kopuş ve salt zorlamayla değil; zihin, kalp ve vicdan hazırlığını gözeterek aşama aşama kaldırmanın klasik Kur'anî örneği ([docs/05-terbiye-ve-medeniyet.md](docs/05-terbiye-ve-medeniyet.md)):

```mermaid
flowchart LR
    T1["1. Adım (16:67)\nGüzel rızık vs. sarhoş edici ayrımı"] --> T2["2. Adım (2:219)\nZararın faydadan ağır basması"]
    T2 --> T3["3. Adım (4:43)\nSarhoşken namaza yaklaşmama"]
    T3 --> T4["4. Adım (5:90-91)\nKesin yasak ve vicdanî kabul"]
```

#### Vaka İncelemesi 5: *İhbar-ı Gaybî*de Yanlışlanabilirlik — Tebbet (`111:1-5`) ve Fetih (`48:27`)

- **Ebû Leheb Meydan Okuması (`111:1-5`):** Tebbet suresinin indirilmesinden ölümüne kadar geçen yıllarda Ebû Leheb'in, zahiren bile *"ben de müslüman oldum"* diyerek sureyi boşa çıkarma imkânına sahip olduğu hâlde bunu yapmaması; *muğlak kâhinlikten* tamamen farklı, yüksek riskli ve açıkça yanlışlanabilir bir beyan örneği olarak incelenir.
- **Hudeybiye Sonrası Emniyet Müjdesi (`48:27`):** Hudeybiye Antlaşması'nın zahiren aleyhte ve ümit kırıcı göründüğü günlerde, müminlerin güven içinde Mescid-i Harâm'a gireceği haberinin verilmesi ve bunun tarihî olarak tahakkuku ([docs/03-ihbar-i-gaybi.md](docs/03-ihbar-i-gaybi.md)).

| Doğrulama Ölçütü | Belirsiz Kâhinlik / Muğlak Öngörü | Kur'an'daki *İhbar-ı Gaybî* Örnekleri |
| :--- | :--- | :--- |
| **Zaman Aralığı** | "Bir gün, ileride" gibi sınırsız ifade | `30:2-4`: *bid'a sinîn* (3–9 yıl) gibi ölçülebilir aralık |
| **Risk ve Yanlışlanabilirlik** | Her yöne çekilebilir çift anlamlı söz | `111:1-5`: Tek bir zahirî iman beyanıyla yanlışlanabilir açık ifade |
| **Nüzul Bağlamı Uyumu** | Olay gerçekleştikten sonra geriye dönük kurgu | Mekkî/Hudeybiye dönemi şartlarında umulmayan tersine dönüş (`48:27`) |
| **Amaç** | Merak giderme veya güç gösterisi | Hidayet, teselli ve nübüvvetin doğrulanması |

#### Vaka İncelemesi 6: Kâinat Kitabı, Teknik Ufuk ve *İşarî* Okuma Sınırları (`34:10-12`, `51:47`)

[docs/06-kainat-ve-ilmi-isaretler.md](docs/06-kainat-ve-ilmi-isaretler.md) modülü, tabiat ve teknik içerikli ayetleri iki katmanda ayırarak okur:

| Ayet | Geleneksel / İcmalî Anlam | Disiplinli *İşarî* Okuma | Kaçınılan *Konkordizm* |
| :--- | :--- | :--- | :--- |
| **`34:10-12`** (Sebe') | Hz. Davud'a demirin yumuşatılması; Hz. Süleyman'ın emrine rüzgâr ve erimiş bakır kaynağının verilmesi | *20. Söz (İkinci Makam)*: İnsanlığın metalurji, sanayi ve hava ulaşımı/mesafe kısaltma sanatlarına çizilmiş *nihayet hudutlar* | Ayetlerin modern bir mühendislik şartnamesi veya uçak/fabrika tarifi olduğunu iddia etmek |
| **`51:47`** (Zâriyât) | Göğün kudretle bina edilmesi ve *"Biz onu genişletenleriz"* (*le-mûsi'ûn*) ifadesi | Arapça klasik semantik alanı içinde genişlik/genişletme anlamı; modern kozmoloji gözlemleriyle *işarî* uyum | Ayetin tek bir güncel astrofizik modelinin veya denkleminin kesin ispatı olduğunu öne sürmek |
| **`21:30` & `21:33`** (Enbiyâ) | Göklerin ve yerin bitişikken ayrılması (*retk/fetk*); her canlının sudan yaratılması; gök cisimlerinin yörüngede (*felek*) hareketi | Köken birliği, suyun hayat için vazgeçilmezliği ve kozmik nizam fikrine tevhid nazarıyla işaret | Sabit olmayan alt hipotezleri doğrudan lafza eşitlemek |

### B. Risale-i Nur Külliyatı'ndan Alıntılar ve Muvazeneler

#### 1. İki Büyük Kitap: *Tekvîn* ve *Kelâm*
*Sözler — Yirmi Beşinci Söz (Birinci Şuâ)*'da Allah'ın iki büyük kitabı olduğu vurgulanır: **kudret ve tekvîn sıfatından** gelen *kitab-ı kebir-i kâinat* (harfleri yıldızlar, kelimeleri gezegenler ve canlılar olan büyük kitap) ile **kelâm sıfatından** gelen *Kur'an-ı Kerim* (o kâinat kitabının maksat ve manalarını açıklayan ezelî tercüme). Ayrıntılı tahlil: [docs/00-mahiyet-ve-tarif.md](docs/00-mahiyet-ve-tarif.md).

#### 2. Zamanüstü Gençlik (*Şebabet*)

> **"Zaman ihtiyarladıkça Kur'an gençleşiyor, rümuzu tavazzuh ediyor."**  
> — *Bediüzzaman Said Nursî, Mektubat — Hakikat Çekirdekleri (Cümle No: 79)*

Bu vecize, *25. Söz*'ün *Üçüncü Şule* bahislerinde tekrar-ı tilavetin usandırmaması (**ekmek ve temel gıda temsili**: insan her gün aynı meyveyi tüketse bıkar, ancak ekmek ve su gibi temel ihtiyaçlar her gün yenilse de usandırmaz) ve metnin değişmeden her asrın sorusuna yeni anlam tabakaları üretmesi üzerinden detaylandırılır: [docs/04-sebabet-ve-tazelik.md](docs/04-sebabet-ve-tazelik.md).

#### 3. *On İkinci Söz*: Felsefenin Hâlis Tilmizi vs. Kur'an'ın Hâlis Tilmizi

*Sözler — On İkinci Söz (Birinci, İkinci ve Üçüncü Esas)*, vahiy merkezli Kur'an hikmeti ile vahiyden kopuk/maddeci felsefe hikmetini hem **bireysel ahlak** hem de **toplumsal düzen** katmanlarında karşılaştırır:

| Düzlem / Ölçüt | Vahiyden Kopuk Felsefe Hikmeti | Kur'an Hikmeti |
| :--- | :--- | :--- |
| **Varlığa Bakış (*1. Esas*)** | Maddede kendine bakan yönü (*mânâ-yı ismî*) öne çıkarır | Yaratıcısına işaret eden yönü (*mânâ-yı harfî*) okur |
| **Bireysel Tip (*2. Esas*)** | Zahiren mağrur ama özünde sığınaksız; geçici menfaat uğruna eğilebilen tip | *Abd-i azîz*: Allah'tan başkasına boyun eğmeyen, tevazulu ama ruhen güçlü kul |
| **Dayanak (*Nokta-i İstinat*)** | **Kuvvet** (*tabiatında tecavüz vardır*) | **Hak** (*tabiatında ittifak vardır*) |
| **Hedef (*3. Esas*)** | **Menfaat** (*sınırlı olduğu için boğuşma doğurur*) | **Fazilet** ve rıza-i İlâhî (*dayanışma doğurur*) |
| **Hayat Düsturu** | **Cidâl** (*çatışma ve rekabet*) | **Teâvün** (*yardımlaşma ve tesanüd*) |
| **Nefs Terbiyesi** | Hevâyı tatmin ve çoğaltma | İhtiyaçları dengeleme ve nefsi tezkiye |

#### 4. *Yirminci Söz (İkinci Makam)*: Peygamber Mucizeleri ve Teknik Ufuk
Bediüzzaman, `34:10-12` (Hz. Davud'a demirin yumuşatılması ve Hz. Süleyman'ın rüzgârla geniş mesafeler katetmesi) gibi kıssaları yalnızca tarihî harikalar olarak değil, **insanlığın ilmî ve teknik ilerleyişine çizilmiş *nihayet hudutlar*** olarak okur. Bu yaklaşım, zoraki konkordizme düşmeden kâinat ve sanatla diyalog kurmanın özgün bir örneğidir: [docs/06-kainat-ve-ilmi-isaretler.md](docs/06-kainat-ve-ilmi-isaretler.md).

#### 5. *On Dokuzuncu Mektup*: Toplumsal Dönüşüm Hızı ve Islah Kıyaslaması
*Mektubat — On Dokuzuncu Mektup*'ta vurgulandığı üzere, büyük bir toplumdan sıradan ve küçük bir alışkanlığı kaldırmak bile asırlar ve ağır yaptırımlar gerektirir. Buna karşılık Kur'an, son derece köklü Câhiliye alışkanlıklarını (kan davaları, içki, kız çocuklarının diri diri gömülmesi, kabile taassubu) kısa sürede vicdanî bir kabulle söküp yerine **adalet (`4:135`, `5:8`), emanet (`4:58`), şûra (`42:38`) ve eşitlik (`49:13`)** ilkelerini yerleştirmiştir ([docs/05-terbiye-ve-medeniyet.md](docs/05-terbiye-ve-medeniyet.md)).

### C. Klasik ve Çağdaş Akademik Perspektif Sentezleri

- **Rummânî ve Bâkıllânî (*en-Nüket*; *İ'câzü'l-Kur'ân*):** Kur'an'ın belagat mertebesi şiir ve sec‘ gibi beşerî kalıplarla örtüşmeyen bağımsız bir yapıdır; *ihbar-ı gaybî* bu dil mucizesini tarihî eksende tamamlar.
- **Abdülkâhir el-Cürcânî (*Delâilü'l-İ'câz*):** Tekil kelimeler cümle dışında üstünlük veya fesahat tekeline sahip değildir; kelamın mucizevi gücü, kelimelerin **nahiv kurallarına ve zihinsel anlama göre birbirine bağlanmasından (*nazm*)** doğar.
- **Şâtıbî (*el-Muvâfakât*):** *Makâsıdü'ş-şerîa* (dinin, nefsin, aklın, neslin ve malın korunması) çerçevesi, `16:90`, `4:58`, `5:90-91` ve `49:13` gibi ayetlerin oluşturduğu toplumsal hukuk ve ahlak mimarisiyle doğrudan örtüşür.
- **Muhammed Abdullah Draz (*en-Nebeü'l-Azîm*):** Her surenin girişi, gelişimi ve kapanışı birbirini taşıyan mimari bir bütün (*vahdetü's-sûre*) oluşturur; bir parçayı çıkarmak veya yerini değiştirmek tüm kubbenin dengesini bozar.
- **Toshihiko Izutsu (*God and Man in the Quran*, 1964):** Kur'an, mevcut Arapça söz varlığını sıfırdan icat etmeden yeniden yapılandırmış; *mürüvvet* (kabilevî erdem) ve *asabiyet* merkezli Câhiliye dünya görüşünü, *takvâ* ve *ümmet* merkezli bütüncül bir tevhid dünya görüşüne dönüştürmüştür.

---

## Delil Matrisi ve Karşılaştırmalı Muvazene Panosu

### A. Yedi Modülün Özet Delil Matrisi

| Modül | Delil Başlığı | Ana İddia | Risale-i Nur Dayanak Eksenleri | Atıf Sayısı ve Öne Çıkan `Sure:Ayet` |
| :--- | :--- | :--- | :--- | :--- |
| [00](docs/00-mahiyet-ve-tarif.md) | **Mahiyet ve Tarif** | Kâinat kitabının tercümesi olarak *tevhid, nübüvvet, haşir, adalet* eksenli hidayet | *25. Söz* (Birinci Şuâ), *İşârâtü'l-İ'câz* (Mukaddime), *19. Söz* | `6` — `2:2`, `16:89`, `17:9`, `25:1`, `41:53`, `42:52` |
| [01](docs/01-belagat-ve-fesahat.md) | **Belagat ve Fesahat** | Nazım, îcâz, îtnâb, *tahaddi* ve 23 yıllık üslup uyumunda beşer taklidine kapalı bütünlük | *25. Söz* (Birinci Şule / Üçüncü Şuâ), *İşârâtü'l-İ'câz* | `8` — `1:1-7`, `2:3`, `2:23-24`, `4:82`, `10:38`, `11:13`, `17:88`, `52:33-34` |
| [02](docs/02-camiiyet-ve-hikmet.md) | **Câmi'iyet (Kapsayıcılık)** | Tek bir hitabın avam, havas, fıkıh, kelam ve ahlak katmanlarını eşzamanlı beslemesi | *25. Söz* (İkinci Şuâ), *12. Söz*, *25. Lem'a*, *10. Söz*, *26. Söz* | `6` — `6:59`, `16:89`, `31:27`, `39:23`, `57:3-4`, `67:2-3` |
| [03](docs/03-ihbar-i-gaybi.md) | **İhbar-ı Gaybî** | Geçmiş ümmetler, geleceğe dair sınanabilir haberler ve yanlışlanabilir meydan okumalar | *25. Söz* (İkinci Şule / Üçüncü Nur), *19. Mektup*, *Sikke-i Tasdik-i Gaybî* | `9` — `3:44`, `5:67`, `11:49`, `12:102`, `15:9`, `24:55`, `30:2-4`, `48:27`, `111:1-5` |
| [04](docs/04-sebabet-ve-tazelik.md) | **Şebabet ve Tazelik** | Asırlar geçtikçe yıpranmama, tekrar usandırmama ve her çağda taze cevap üretme | *25. Söz* (Üçüncü Şule), *Mektubat* (*Hakikat Çekirdekleri*), *Münazarat*, *Hutbe-i Şamiye* | `5` — `15:9`, `18:109`, `39:23`, `41:41-42`, `54:17` |
| [05](docs/05-terbiye-ve-medeniyet.md) | **Terbiye ve Medeniyet** | Dağınık ve çatışmacı bir yapıdan hukuk, ahlak, şûra ve kurum üretme kapasitesi | *19. Mektup*, *25. Söz* (Üçüncü Şule), *12. Söz* (3. Esas), *Hutbe-i Şamiye* | `12` — `16:67`, `2:219`, `4:43`, `5:90-91`, `3:103`, `3:110`, `4:58`, `4:135`, `5:8`, `16:90`, `42:38`, `49:13` |
| [06](docs/06-kainat-ve-ilmi-isaretler.md) | **Kâinat ve İşarî Tefsir** | Tabiat kitabının *mânâ-yı harfî* ile okunması ve yaratılış–hidayet paralelliği | *20. Söz* (2. Makam), *25. Söz*, *30. Söz*, *7. Şuâ* | `8` — `21:30`, `21:33`, `23:12-14`, `34:10-12`, `36:38-40`, `41:53`, `51:47`, `67:3-4` |

### B. Depo Genelindeki Dört Ana *Mizan ve Muvazene* Ekseni

| Muvazene Ekseni | Alternatif / Sorunlu Yaklaşım | Kur'anî Delil / Depo Yaklaşımı | İlgili Modül |
| :--- | :--- | :--- | :--- |
| **Belagat ve Üslup** | Beşer şiiri: şairden şaire dalgalanan, bazen süs uğruna manayı daraltan (*tekellüf*) yapı | 23 yılda kesintisiz *tenâsüb*; lafız tamamen manaya hizmet eder, tekrar direnci yüksektir | [docs/01](docs/01-belagat-ve-fesahat.md) |
| **Gaybî Haberler** | Belirsiz kâhinlik: sınırsız zaman aralığı, her yöne çekilebilen çift anlamlı sözler | Ölçülebilir aralık (`30:2-4`: *bid'a sinîn*) ve açık yanlışlanabilirlik (`111:1-5`) | [docs/03](docs/03-ihbar-i-gaybi.md) |
| **Zamanla İlişki** | Beşerî teori/kanun: güncel kalmak için sürekli revizyon ister, tekrarda bıkkınlık verir | Sabit lafız (`15:9`, `41:41-42`), *kût-ı rûhî* niteliğinde tekrar (`39:23`), tükenmez derinlik (`18:109`) | [docs/04](docs/04-sebabet-ve-tazelik.md) |
| **Bilim ve Tabiat** | Hatalı *konkordizm*: ayeti geçici bilimsel teoriye bağlayıp teori değişince tartışmaya açma | *Hidayet vs. Fen* ilkesiyle sabit *işarî* ve *icmalî* anlamı koruma; *mânâ-yı harfî* bakışı | [docs/06](docs/06-kainat-ve-ilmi-isaretler.md) |

---

## Sık Sorulan Sorular ve Metodolojik Netleştirmeler

**1. Bu depo "Kur'an'da her modern bilimsel buluş açıkça yazılmıştır" iddiasını savunuyor mu?**  
Hayır. *Hidayet vs. Fen* ilkesi uyarınca Kur'an bir fizik, astronomi veya biyoloji ders kitabı değildir. [docs/06-kainat-ve-ilmi-isaretler.md](docs/06-kainat-ve-ilmi-isaretler.md) modülü, geçici teorilerle yapılan zorlama *konkordizme* açıkça mesafe koyar; Gazzâlî'nin ihtiyatını ve *20. Söz (İkinci Makam)*'daki *işarî / nihayet hudut* yaklaşımını esas alır.

**2. Arapça bilmeyen bir okuyucu belagat ve nazım delilinden nasıl yararlanabilir?**  
Çeviri üzerinden "Arapça üslubu çok güzel" demek metodolojik olarak zayıf kalır. Bunun yerine [docs/01-belagat-ve-fesahat.md](docs/01-belagat-ve-fesahat.md) ve [kaynakca/klasik-belagat-notlari.md](kaynakca/klasik-belagat-notlari.md) dosyaları; **cümle içi yapısal sıralama (nazım)**, **aşama aşama *tahaddi* bağlamı**, **23 yıllık metin içi tutarlılık (`4:82`)** ve **Draz'ın sure bütünlüğü (*vahdetü's-sûre*)** eksenleriyle erişilebilir bir analiz sunar.

**3. *Câmi'iyet*, Kur'an'ın ansiklopedik bir kitap olduğu anlamına mı gelir?**  
Hayır. *25. Söz*'deki *câmi'iyet*, her teknik veya ansiklopedik detayın lafzan yer almasını değil; itikat, ibadet, ahlak, hukuk, sosyoloji ve kozmolojiye dair **temel umdelerin ve çekirdek ilkelerin** tek metinde çelişmeden ve her muhatap tabakasına hitap ederek bir arada tutulmasını ifade eder ([docs/02-camiiyet-ve-hikmet.md](docs/02-camiiyet-ve-hikmet.md)).

**4. *Şebabet ve tazelik*, metnin her çağda istenilen anlama çekilebileceği bir rölativizm midir?**  
Hayır. *Şebabet*, tevatürle sabit metin bütünlüğü (`15:9`, `41:41-42`) ve *muhkemât* / *usul-i tefsir* sınırları içinde **anlam derinliğinin tükenmemesi** olgusudur ([docs/04-sebabet-ve-tazelik.md](docs/04-sebabet-ve-tazelik.md)).

**5. *Sikke-i Tasdik-i Gaybî* veya ebced/cifrî işaretler depoda nasıl konumlandırılıyor?**  
[docs/03-ihbar-i-gaybi.md](docs/03-ihbar-i-gaybi.md) modülünde birincil delil statüsü, **lafzî açıklığa ve tarihî sınanabilirliğe sahip** ayetlere verilir (`30:2-4`, `48:27`, `15:9`, `111:1-5`). *Sikke-i Tasdik-i Gaybî* gibi eserlerdeki *işarî/cifrî* yorumlar ise doğrudan itikadî zorunluluk değil, müellifin hususi istinbat ve işaret okumaları olarak ayrı kategoride değerlendirilir.

**6. *On İkinci Söz*'deki "felsefe hikmeti" eleştirisi bütün bilimsel ve aklî faaliyetlere mi yöneliktir?**  
Hayır. [docs/02-camiiyet-ve-hikmet.md](docs/02-camiiyet-ve-hikmet.md) notunda da belirtildiği üzere bu eleştiri bütün aklî çabaya değil; **nübüvvetten ve vahiyden kopmuş, salt maddeci, *mânâ-yı ismî* ve kuvvet/menfaat merkezli** dünya görüşüne yöneliktir.

**7. *İhbar-ı gaybî* haberlerinin "olay gerçekleştikten sonra kurgulandığı" itirazı nasıl değerlendirilir?**  
[docs/03-ihbar-i-gaybi.md](docs/03-ihbar-i-gaybi.md) modülünde bir haberin delil gücü üç nesnel ölçütle sınanır: (1) ayet metninin lafzî açıklığı, (2) nüzul tarihinin olay gerçekleşmeden önce oluşu (ör. Mekkî `30:2-4` ve Hudeybiye dönemi `48:27`) ve (3) tarihî sonucun bağımsız kaynaklarla doğrulanabilirliği.

**8. Tarihte Müslüman toplumların yaşadığı adaletsizlikler ve krizler *Terbiye ve Medeniyet* deliliyle çelişir mi?**  
Hayır. [docs/05-terbiye-ve-medeniyet.md](docs/05-terbiye-ve-medeniyet.md) modülünde **ideal norm** (Kur'an'ın emrettiği `4:58`, `4:135`, `5:8`, `42:38`, `49:13` ilkeleri) ile **tarihî gerçeklik** (sonraki dönem devlet ve toplumların başarıları kadar hataları da) titizlikle ayrılır; *Münazarat* ve *Hutbe-i Şamiye*'de gerileme Kur'an'ın eskimesine değil, bu sabit ilkelerin terk edilmesine bağlanır.

---

## Temel Kavramlar ve Kavram Sözlüğü

Tam liste ve klasik kaynak bağlamı için [kaynakca/klasik-belagat-notlari.md](kaynakca/klasik-belagat-notlari.md) dosyasına bakınız.

| Kavram | Kısa Tanım |
| :--- | :--- |
| **Âyât-ı Tekvîniye** | Kâinattaki varlık, düzen ve yaratılış kanunları; "kâinat kitabının ayetleri". |
| **Belagat** | Sözün *muktezâ-yı hâle* (muhatap, bağlam ve maksada) tam uygun ve tesirli söylenmesi. |
| **Bid'a Sinîn** | Arapçada 3 ilâ 9 arasındaki yılları ifade eden ölçülebilir zaman aralığı (`30:2-4`). |
| **Câmi'iyet** | Tek bir metnin lafız, mana, ilim, üslup ve muhatap tabakalarında eşzamanlı kapsayıcılığı. |
| **Cezalet** | Kelamın heybet, sağlamlık, vekar ve yüksek anlam gücü taşıması. |
| **Fesahat** | Kelime ve cümlelerin telaffuz, sarf ve nahiv bakımından kusursuz ve akıcı olması. |
| **Hıfz-ı Kur'an** | Kur'an'ın metin bütünlüğünün tevatür ve ilâhî teminatla korunması (`15:9`). |
| **İ'câz** | Kur'an'ın benzerini getirme hususunda beşerî gücü âciz bırakan İlâhî üstünlüğü. |
| **Îcâz / Îtnâb** | Az sözle geniş mana ifade etme (*îcâz*) vs. maksadın gerektirdiği ölçüde sözü açma (*îtnâb*). |
| **İhbar-ı Gaybî** | Geçmişe, geleceğe veya duyu ötesi hakikatlere dair verilen, tarihî/aklî olarak doğrulanan haber. |
| **İsmet / İstihlâf** | Tebliğde Peygamber'in korunması (`5:67`) ve iman/salih amel sahiplerinin istikrar bulması (`24:55`). |
| **Konkordizm** | Dinî metinleri geçici veya değişken bilimsel teorilerle zorlama biçimde birebir eşleştirme hatası. |
| **Kût-ı Rûhî** | Ruh ve kalp için ekmek/su hükmündeki temel gıda; tekrar-ı tilavette usandırmama temsili (*25. Söz*). |
| **Makâsıd-ı Erbaa** | Kur'an'ın dört ana maksadı: *Tevhid, Nübüvvet, Haşir, Adalet ve İbadet* (*İşârâtü'l-İ'câz*). |
| **Mânâ-yı Harfî / İsmî** | Varlığı Sanatkârına işaret eden mektup gibi okuma (*harfî*) vs. kendi adına bağımsız okuma (*ismî*). |
| **Mesânî** | Birbirine benzeyen, uyumlu ve tekrar okundukça tazeliğini koruyan ayet dokusu (`39:23`). |
| **Mizan / Muvazene** | Ölçü ve karşılaştırmalı muhakeme yöntemi. |
| **Muhkem / Müteşâbih** | Anlamı açık ve kesin hükümler (*muhkem*) vs. çok katmanlı/benzetmeli ifadeler (*müteşâbih*). |
| **Muktezâ-yı Hâl** | Sözün muhatabın seviyesine, zamanına, bağlamına ve maksadına tam uygun düşmesi. |
| **Nazm** | Kelimelerin tekil sözlük anlamlarıyla değil, cümle içi diziliş, bağlam ve maksatla kurduğu organik bütün. |
| **Retk / Fetk** | Bitişik olma (*retk*) ve ayrılma (*fetk*) kavramları; göklerin ve yerin köken birliği bağlamında (`21:30`). |
| **Sarfe** | *İ'câz*ı metnin içsel üstünlüğüne değil, insanların nazire yazmaktan alıkonulmasına bağlayan erken kelam teorisi. |
| **Selâset** | Sözün zorlama ve pürüz olmadan akıcı biçimde anlaşılabilmesi. |
| **Şebabet** | Asırlar geçse de yıpranmayan gençlik, canlılık ve her çağda taze karşılık üretme niteliği. |
| **Tahaddi** | Kur'an'ın muhaliflere "benzerini getirin" şeklindeki aşamalı meydan okuması. |
| **Tedricilik** | İnsan fıtratını ve toplumsal hazırlığı gözeterek hükümleri aşama aşama yerleştirme metodu. |
| **Tenâsüb** | Parçalar, ayetler ve sureler arasındaki yapısal orantı, uyum ve iç tutarlılık. |
| **Tenezzülât-ı İlâhiye** | İlâhî kelamın insan idrak kapasitesine rahmet ve hikmetle hitap edecek seviyede inmesi. |
| **Tevatür** | Yalan üzere birleşmesi imkânsız geniş topluluklarca kesintisiz aktarılarak metin sabitliğini sağlayan nakil. |
| **Tibyân** | Açık ve kuşatıcı beyan; Kur'an'ın temel hidayet hakikatlerini açıklayıcılık vasfı (`16:89`). |
| **Vahdetü's-Sûre** | Bir surenin başından sonuna tek bir ana tema etrafında örülmüş mimari bütünlüğü (Draz). |
| **Vücûh ve Nezâir** | Kur'an'daki bir kelimenin farklı bağlamlarda kazandığı tutarlı çok anlamlılık ilişkisi. |

---

## Dizin Yapısı, İndeks Dağılımı ve Görsel Atlas

### A. Depo Dizin Yapısı

```text
mucizat-i-kuraniye/
├── README.md                              # Bu ana başvuru ve mimari kılavuz
├── LICENSE                                # MIT Lisansı
├── .github/
│   ├── workflows/
│   │   └── validate.yml                   # GitHub Actions otomatik doğrulama ve test hattı
│   ├── ISSUE_TEMPLATE/
│   │   └── yeni-delil-onerisi.md          # Yeni delil / vaka çalışması öneri şablonu
│   └── PULL_REQUEST_TEMPLATE.md           # PR epistemolojik ve teknik kontrol listesi
├── assets/
│   └── images/
│       ├── hero-banner.jpg                # Ana kapak levhası
│       ├── mahiyet-ve-uc-sua.jpg          # docs/00 görsel levhası
│       ├── belagat-ve-camiiyet.jpg        # docs/01, docs/02 ve docs/07 görsel levhası
│       ├── gayb-ve-tazelik.jpg            # docs/03 ve docs/04 görsel levhası
│       └── medeniyet-ve-kainat.jpg        # docs/05 ve docs/06 görsel levhası
├── docs/
│   ├── 00-mahiyet-ve-tarif.md             # Mahiyet, yedi katmanlı tarif ve Üç Şuâ
│   ├── 01-belagat-ve-fesahat.md           # Nazım, belagat, fesahat ve 5 aşamalı tahaddi
│   ├── 02-camiiyet-ve-hikmet.md           # Câmi'iyet, tenezzülât-ı İlâhiye ve 12. Söz
│   ├── 03-ihbar-i-gaybi.md                # Mazi, istikbal, kronoloji doğrulaması ve hakâik
│   ├── 04-sebabet-ve-tazelik.md           # Metin sabitliği, ekmek temsili ve tazelik
│   ├── 05-terbiye-ve-medeniyet.md         # Tedricilik, adalet, emanet, şûra ve eşitlik
│   ├── 06-kainat-ve-ilmi-isaretler.md     # İşarî tefsir, 20. Söz ve Hidayet vs. Fen sınırı
│   └── 07-sure-butunlugu-ve-semantik.md   # Vahdetü's-sûre (Draz) ve semantik ağ (Izutsu)
├── kaynakca/
│   ├── kirk-vecih-haritasi.md             # 25. Söz Kırk Vecih tam indeks ve modül haritası
│   ├── risale-i-nur-indeksi.md            # 19 külliyat bölümü–modül eşleştirmesi
│   ├── ayet-ve-sure-haritasi.md           # 58 benzersiz Sure:Ayet tam sure sırası indeksi
│   └── klasik-belagat-notlari.md          # Klasik/çağdaş müellifler ve kavram sözlüğü
├── katkida-bulunma/
│   ├── KATKI_REHBERI.md                   # Branch, commit, epistemoloji ve PR kuralları
│   └── DELIL_SABLONU.md                   # Standart 7 bölümlü delil modülü şablonu
└── scripts/
    ├── check-refs.py                      # Otomatik dosya, bağlantı, aralık ve indeks denetçisi
    ├── search-index.py                    # Sıfır bağımlılıklı CLI ayet/Risale/terim arama aracı
    └── test_scripts.py                    # Doğrulayıcı ve arama CLI birim testleri
```

### B. Modül Bazlı `Sure:Ayet` Atıf Dağılımı

`docs/` altındaki 8 modülde toplam **69 modül atfı** ve **58 benzersiz indekslenmiş `Sure:Ayet`** referansı bulunur:

| Modül | Dosya | Atıf Sayısı | Ana Odak / Köprü Ayetler |
| :--- | :--- | :---: | :--- |
| **00** | [00-mahiyet-ve-tarif.md](docs/00-mahiyet-ve-tarif.md) | `6` | `2:2` (`07`), `16:89` (`02`), `41:53` (`06`) |
| **01** | [01-belagat-ve-fesahat.md](docs/01-belagat-ve-fesahat.md) | `8` | `2:3` (`07`), `4:82` (`07`) |
| **02** | [02-camiiyet-ve-hikmet.md](docs/02-camiiyet-ve-hikmet.md) | `6` | `16:89` (`00`), `39:23` (`04`) |
| **03** | [03-ihbar-i-gaybi.md](docs/03-ihbar-i-gaybi.md) | `9` | `15:9` (`04`) |
| **04** | [04-sebabet-ve-tazelik.md](docs/04-sebabet-ve-tazelik.md) | `5` | `15:9` (`03`), `39:23` (`02`) |
| **05** | [05-terbiye-ve-medeniyet.md](docs/05-terbiye-ve-medeniyet.md) | `12` | `4:58`, `4:135`, `5:8`, `49:13` (`07`) |
| **06** | [06-kainat-ve-ilmi-isaretler.md](docs/06-kainat-ve-ilmi-isaretler.md) | `8` | `41:53` (`00`) |
| **07** | [07-sure-butunlugu-ve-semantik.md](docs/07-sure-butunlugu-ve-semantik.md) | `15` | `2:143`, `12:1-3`, `12:111`, `103:1-3`, `108:1-3`, `112:1-4` |
| **Toplam** | **8 Modül** | **69 atıf (`58` benzersiz)** | Tam dizin: [ayet-ve-sure-haritasi.md](kaynakca/ayet-ve-sure-haritasi.md) |

### C. Görsel Atlas

Depodaki tüm levhalar klasik tezhip, İslam geometrisi ve astronomi estetiğiyle (lapis mavisi, antik altın varak, parşömen fildişi ve zümrüt aksanlarla) metin içermeyen saf sembolizm diliyle **Nano Banana** kullanılarak üretilmiştir:

| Levha | Tema | İlgili Modül(ler) |
| :--- | :--- | :--- |
| ![Kur'an'ın Mahiyeti ve Üç Şuâ](assets/images/mahiyet-ve-uc-sua.jpg) | **Mahiyet ve Üç Şuâ** — Kâinat kitabının tercümesi olarak Kur'an | [00-mahiyet-ve-tarif.md](docs/00-mahiyet-ve-tarif.md) |
| ![Belagat, Nazım ve Câmi'iyet](assets/images/belagat-ve-camiiyet.jpg) | **Belagat ve Câmi'iyet** — İç içe nazım simetrisi ve çok katmanlı bütünlük | [01](docs/01-belagat-ve-fesahat.md) · [02](docs/02-camiiyet-ve-hikmet.md) |
| ![İhbar-ı Gaybî ve Şebabet](assets/images/gayb-ve-tazelik.jpg) | **İhbar-ı Gaybî ve Şebabet** — Ufuk çizgisi ve asırlarca taze kalan tezhip | [03](docs/03-ihbar-i-gaybi.md) · [04](docs/04-sebabet-ve-tazelik.md) |
| ![Terbiye, Medeniyet ve Kâinat Nizamı](assets/images/medeniyet-ve-kainat.jpg) | **Medeniyet ve Kâinat** — Kozmik yörünge düzeni, mizan ve adalet | [05](docs/05-terbiye-ve-medeniyet.md) · [06](docs/06-kainat-ve-ilmi-isaretler.md) |

---

## Kapsamlı Kaynakça ve Referans Standartları

### 1. Risale-i Nur Külliyatı (Birincil Kaynaklar)
- **Sözler:** *10. Söz (Haşir)*, *12. Söz (Birinci, İkinci ve Üçüncü Esas)*, *19. Söz (Reşhalar)*, *20. Söz (İkinci Makam)*, *25. Söz (Mucizat-ı Kur'aniye — Mukaddime, Birinci–Üçüncü Şuâ ve Şuleler)*, *26. Söz (Kader)*, *30. Söz (Ene ve Zerre)*.
- **Mektubat:** *19. Mektup (Mucizat-ı Ahmediye — gaybî ihbar ve terbiye bahisleri)* ve *Hakikat Çekirdekleri* (Cümle No: 79).
- **İşârâtü'l-İ'câz:** *Mukaddime* (*Makâsıd-ı Erbaa* ve Hikmet–Beşer Muhaveresi), Fâtiha ve Bakara suresinin ilk ayetlerinin belagat ve nazım tahlilleri.
- **Şuâlar, Lem'alar ve Lâhika/Diğer Eserler:** *7. Şuâ (Âyetü'l-Kübrâ)*, *25. Lem'a (Hastalar Risalesi)*, *Sikke-i Tasdik-i Gaybî*, *Münazarat*, *Hutbe-i Şamiye*.
- Tam bölüm–modül eşleştirmesi: [kaynakca/risale-i-nur-indeksi.md](kaynakca/risale-i-nur-indeksi.md).

### 2. Klasik *İ'câz*, Belagat, Kelam ve Tefsir Literatürü
- **Rummânî**, *en-Nüket fî İ'câzi'l-Kur'ân* (ö. 384/994).
- **Hattâbî**, *Beyânü İ'câzi'l-Kur'ân* (ö. 388/998).
- **Bâkıllânî**, *İ'câzü'l-Kur'ân* (ö. 403/1013).
- **Abdülkâhir el-Cürcânî**, *Delâilü'l-İ'câz* ve *Esrârü'l-Belâğa* (ö. 471/1078).
- **Râgıb el-İsfahânî**, *el-Müfredât* ve tefsir usulü yaklaşımı (ö. 502/1108).
- **İmam Gazzâlî**, *Tehâfütü'l-Felâsife* (ö. 505/1111).
- **Zemahşerî**, *el-Keşşâf ‘an Hakāʾiki Ğavâmidi't-Tenzîl* (ö. 538/1144).
- **Kâdî Iyâz**, *eş-Şifâ bi-ta'rîfi hukūki'l-Mustafâ* (ö. 544/1149).
- **Fahreddin er-Râzî**, *Mefâtîhu'l-Gayb* (*et-Tefsîrü'l-Kebîr*, ö. 606/1209).
- **Sekkâkî**, *Miftâhu'l-Ulûm* (ö. 626/1229).
- **Hatîb el-Kazvînî**, *Telhîsü'l-Miftâh* ve *el-Îzâh* (ö. 739/1338).
- **Şâtıbî**, *el-Muvâfakât* (ö. 790/1388) — *makâsıdü'ş-şerîa* çerçevesi.
- **Zerkeşî**, *el-Burhân fî Ulûmi'l-Kur'ân* (ö. 794/1392).
- **Suyûtî**, *el-İtkân fî Ulûmi'l-Kur'ân* (ö. 911/1505).
- Ayrıntılı notlar ve kavram sözlüğü: [kaynakca/klasik-belagat-notlari.md](kaynakca/klasik-belagat-notlari.md).

### 3. Çağdaş Araştırmalar ve Ansiklopedi Kaynakları
- **Mustafa Sâdık er-Râfiî**, *İ'câzü'l-Kur'ân ve'l-Belâgatü'n-Nebeviyye* (ö. 1937).
- **Muhammed Abdullah Draz**, *en-Nebeü'l-Azîm* (Türkçe: *En Mühim Mesaj: Kur'an*, ö. 1958).
- **Toshihiko Izutsu**, *God and Man in the Quran: Semantics of the Quranic Weltanschauung* (1964).
- **TDV *İslâm Ansiklopedisi***: *"İ‘câzü’l-Kur’ân"*, *"Rûm Suresi"*, *"Herakleios"*, *"Delâilü’l-i‘câz"* ve *"Nazım"* maddeleri.

### 4. Ayet, Sure ve Kırk Vecih İndeksleri
- Depoda atıf yapılan 58 benzersiz `Sure:Ayet` referansının sure sırasına göre tam dizini: [kaynakca/ayet-ve-sure-haritasi.md](kaynakca/ayet-ve-sure-haritasi.md).
- *25. Söz*'deki kırk vechin tematik ve modül eşleştirmeli tam haritası: [kaynakca/kirk-vecih-haritasi.md](kaynakca/kirk-vecih-haritasi.md).

### 5. Atıf Yazım Standartları

```text
Kur'an Referansı : Sure:Ayet veya Sure:Baslangic-Bitis  (Örn: 2:23-24, 30:2-4)
Risale-i Nur     : Eser — Bölüm No (Alt Bölüm / Şuâ / Şule / Nur / Makam / Esas)
                   (Örn: Sözler — 25. Söz (İkinci Şule, Üçüncü Nur))
Klasik / Çağdaş  : Müellif, Eser Adı (Bölüm veya Kavram Başlığı)
                   (Örn: Abdülkâhir el-Cürcânî, Delâilü'l-İ'câz — Nazım Teorisi)
```

---

## İçerik Ekleme, Doğrulama Protokolü ve Yol Haritası

Ayrıntılı kurallar için [katkida-bulunma/KATKI_REHBERI.md](katkida-bulunma/KATKI_REHBERI.md) dosyasını okuyun:

1. **Branch Açın:** `feat/delil-<konu-adi>`, `fix/referans-<dosya>` veya `docs/<kisa-aciklama>` formatını kullanın.
2. **Kaynak Zorunluluğu:** Yeni eklenen her delilde en az bir Kur'an referansı (`Sure:Ayet`) ve bir külliyat/literatür karşılığı bulunsun.
3. **Şablon Kullanın:** Yeni modülleri [katkida-bulunma/DELIL_SABLONU.md](katkida-bulunma/DELIL_SABLONU.md) başlık yapısına göre hazırlayın.
4. **İndeksleri Güncelleyin:** Yeni eklenen `Sure:Ayet` atıflarını [kaynakca/ayet-ve-sure-haritasi.md](kaynakca/ayet-ve-sure-haritasi.md) tablosuna, yeni Risale-i Nur bölümlerini [kaynakca/risale-i-nur-indeksi.md](kaynakca/risale-i-nur-indeksi.md) dosyasına işleyin.
5. **PR Kontrolü:** Metin içi çelişki, eksik dipnot veya imla/transliterasyon tutarsızlıklarını giderdikten sonra doğrulama betiğini çalıştırın ve Pull Request açın.

### Otomatik Doğrulama, CLI Arama ve Testler

Depo kök dizininde doğrulama, birim testleri ve indeks arama araçlarını (yalnızca Python standart kütüphanesiyle) çalıştırabilirsiniz:

```bash
# Tüm dosya, bağlantı, sure:ayet aralığı, başlık ve indeks tutarlılığını doğrula
python scripts/check-refs.py --stats

# Birim testlerini çalıştır
python -m unittest discover -s scripts -p "test_*.py" -v

# İndekslerde hızlı arama yap (ayet, sure, Risale bölümü, terim veya Kırk Vecih)
python scripts/search-index.py --ayet 30:2-4
python scripts/search-index.py --terim vahdet
python scripts/search-index.py --vecih sebabet
```

[scripts/check-refs.py](scripts/check-refs.py) betiği her çalıştırmada ve GitHub Actions CI ([validate.yml](.github/workflows/validate.yml)) üzerinde şu **7 otomatik kontrolü** gerçekleştirir:
1. Zorunlu 16 çekirdek dosyanın (`README.md`, `LICENSE`, 8 modül, 4 kaynakça indeksi, 2 katkı belgesi) varlığı.
2. Markdown dosyalarında dışta unutulmuş bir *markdown kod bloğu sarmalı* bulunmaması.
3. Tüm yerel Markdown ve görsel bağlantılarının geçerli dosyalara işaret etmesi.
4. `docs/` altındaki her modülde `Kur'an Referans`, `Risale-i Nur` ve `Derleyici Notu` başlıklarının, en az bir Risale-i Nur atfının ve en az bir `Sure:Ayet` referansının bulunması.
5. Tüm `Sure:Ayet` referanslarının geçerli sure (`1–114`) ve ayet aralığında olması.
6. `docs/` altında geçen tüm `Sure:Ayet` referanslarının eksiksiz, mükerrer satırsız ve atıfsız kayıt bırakmadan [kaynakca/ayet-ve-sure-haritasi.md](kaynakca/ayet-ve-sure-haritasi.md) dosyasında indekslenmiş olması.
7. `--json` ve `--stats` çıktılarıyla modül bazlı atıf dağılımının doğrulanması.

### Geliştirme Yol Haritası Durumu

- [x] **Kırk Vecih Tam Haritası:** *25. Söz*'ün 40 vechinin alt başlık, örnek ayet ve modülle eşleştirildiği [kaynakca/kirk-vecih-haritasi.md](kaynakca/kirk-vecih-haritasi.md) dosyası eklendi.
- [x] **Sure Bütünlüğü (*Vahdetü's-Sûre*) ve Semantik Ağ Modülü:** Draz (*Asr, Kevser, İhlâs, Yûsuf, Bakara*) ve Izutsu (*takvâ, iman, küfür, adl, zulm, sabır*) analizleri [docs/07-sure-butunlugu-ve-semantik.md](docs/07-sure-butunlugu-ve-semantik.md) modülünde belgelendi.
- [x] **Tarihî Kaynak Çapraz Doğrulaması:** [docs/03-ihbar-i-gaybi.md](docs/03-ihbar-i-gaybi.md) modülüne Bizans–Sâsânî kronikleri ve bağımsız tarih kronolojisi tablosu eklendi.
- [x] **Otomatik CI, Test ve CLI Arama Aracı:** [scripts/search-index.py](scripts/search-index.py), [scripts/test_scripts.py](scripts/test_scripts.py) ve [validate.yml](.github/workflows/validate.yml) eklendi.
- [ ] **Çok Dilli Özetler (EN/AR):** Temel modüller için İngilizce ve Arapça terminoloji özet tabloları eklemek.
- [ ] **Transliterasyon ve İmla Standardizasyonu:** Depo genelinde özel adların ve belagat ıstılahlarının (*i'câz / i'caz*, *nazm / nazım*) otomatik imla denetimiyle uyumlaştırılması.

---

## Sınırlar, Atıf ve Lisans

Bu depo akademik tefsir iddiası taşımaz; **Risale-i Nur merkezli, klasik ve çağdaş *i'câz* literatürüyle diyalog hâlinde sistematik okuma, indeksleme ve tartışma** alanıdır. Depodan faydalanırken şu kısa atıf biçimini kullanabilirsiniz:

```text
mucizat-i-kuraniye — Kur'an'ın İ'câzı, Belagatı ve Risale-i Nur Delil Modülleri Arşivi
https://github.com/bahattinyunus/mucizat-i-kuraniye (MIT Lisansı)
```

Metinlerin ve kaynakçaların açık atıf şartıyla paylaşılması, çoğaltılması ve geliştirilmesi esastır ([LICENSE](LICENSE) dosyasında belirtilen MIT Lisansı koşullarına tabidir).

---

<p align="center">
  <em>“İnsan bu dünyaya ilim ve dua vasıtasıyla tekemmül etmek için gelmiştir.”</em><br>
  <sub>— Bediüzzaman Said Nursî</sub>
</p>
