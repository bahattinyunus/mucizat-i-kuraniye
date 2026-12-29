# Katkı Rehberi

`mucizat-i-kuraniye` deposuna katkıda bulunurken amaç; sloganvari veya doğrulanamayan özetler eklemek değil, **kaynaklı, katmanları ayrılmış ve denetlenebilir bir delil arşivi** oluşturmaktır.

---

## 1. Branch ve Commit Kuralları

Doğrudan `main` dalına değil, aşağıdaki isimlendirme standardıyla yeni bir branch açın:

- Yeni delil veya modül ekleme: `feat/delil-<konu-adi>`
- Referans, ayet veya dizin düzeltmesi: `fix/referans-<dosya>`
- Dokümantasyon/şablon iyileştirmesi: `docs/<kisa-aciklama>`

Örnek commit mesajları:

```text
feat: add tahaddi analysis example to belagat module
fix: correct sure:ayet citation in ihbar-i-gaybi
docs: expand klasik-belagat-notlari glossary
```

---

## 2. Dört Temel Epistemolojik İlke

Pull Request açmadan önce katkınızın şu dört ilkeye uygun olduğundan emin olun:

1. **Hidayet vs. Fen Ayrımı:** Kur'an'ı güncel veya geçici bilimsel teorilerin ders kitabı gibi okumaktan kaçının. Kâinata dair ayetlerde *işarî* ve *icmalî* çerçeveyi koruyun; zorlama *konkordizm* (zoraki eşleştirme) yapmayın.
2. **İç Tutarlılık ve Tahaddi Analizi:** Meydan okuma (*tahaddi*) ve tarihî iddiaları nüzul bağlamı ve Arap belagat geleneğiyle birlikte değerlendirin.
3. **Referans Disiplini:**
   - Her delil modülünde en az bir **Kur'an referansı** (`Sure:Ayet` formatında, örn. `2:23-24`) bulunmalıdır.
   - Her **Risale-i Nur referansında** eser adı, Söz/Mektup/Şuâ/Lem'a numarası ve mümkünse alt bölüm (*Birinci Şuâ*, *İkinci Makam*, *Üçüncü Şule*, *Nükte* vb.) açıkça yazılmalıdır.
4. **Şerh ve Metin Ayrımı:** Kur'an lafzı/meali, Risale-i Nur şerhi, klasik literatür notu ve derleyici yorumu ayrı başlıklar altında tutulmalıdır ([DELIL_SABLONU.md](DELIL_SABLONU.md)).

---

## 3. Şablon ve Transliterasyon Standartları

- Yeni delil modülleri mutlaka [DELIL_SABLONU.md](DELIL_SABLONU.md) başlık yapısına göre hazırlanır.
- Sık kullanılan kavramlarda tutarlı yazım tercih edilir:
  - *i'caz*, *îcâz*, *îtnâb*, *belagat*, *fesahat*, *nazm*, *câmi'iyet*, *ihbar-ı gaybî*, *şebabet*, *tahaddi*, *mizan*, *muvazene*, *tenezzülât-ı İlâhiye*, *mânâ-yı harfî*, *mânâ-yı ismî*.
- Ayet numaraları düz metinde veya satır içi kodda `Sure:Ayet` veya `Sure:Baslangic-Bitis` formatında yazılır (`2:23-24`, `30:2-4`).

---

## 4. İndeks Güncelleme Zorunluluğu

`docs/` altına yeni bir `Sure:Ayet` referansı eklediğinizde:

1. Referansı [kaynakca/ayet-ve-sure-haritasi.md](../kaynakca/ayet-ve-sure-haritasi.md) tablosuna sure sırasına göre ekleyin.
2. Yeni bir Risale-i Nur bölümü kullandıysanız [kaynakca/risale-i-nur-indeksi.md](../kaynakca/risale-i-nur-indeksi.md) dosyasına işleyin.

---

## 5. PR Öncesi Otomatik Doğrulama

Depo kök dizininde aşağıdaki komutu çalıştırarak tüm dosya varlığını, yerel bağlantıları, zorunlu şablon başlıklarını ve ayet indeks tutarlılığını kontrol edin:

```bash
python scripts/check-refs.py --stats
python -m unittest discover -s scripts -p "test_*.py" -v
```

Betikler `0` çıkış koduyla tamamlanmadan PR açılmamalıdır. Aynı kontroller her Push ve Pull Request üzerinde GitHub Actions ([validate.yml](../.github/workflows/validate.yml)) tarafından da otomatik çalıştırılır.

---

## 6. Pull Request Kontrol Listesi

- [ ] `katkida-bulunma/DELIL_SABLONU.md` yapısına uyuldu.
- [ ] Kur'an referans katmanı, Risale-i Nur şerhi ve derleyici notu ayrıldı.
- [ ] Yeni eklenen her `Sure:Ayet` referansı `kaynakca/ayet-ve-sure-haritasi.md` tablosuna işlendi.
- [ ] Zorlama bilimsel eşleştirme veya kaynaksız iddia bulunmuyor.
- [ ] `python scripts/check-refs.py` hatasız geçti.
