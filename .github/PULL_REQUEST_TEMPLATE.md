## Özet

<!-- Eklenen veya güncellenen delil modülü, kaynakça indeksi veya araç hakkında kısa özet -->

## Değişiklik Türü

- [ ] Yeni delil modülü (`docs/`)
- [ ] Kaynakça / indeks güncellemesi (`kaynakca/`)
- [ ] Doğrulama veya CLI betiği iyileştirmesi (`scripts/`)
- [ ] Dokümantasyon / imla / transliterasyon düzenlemesi

## Epistemolojik ve Teknik Kontrol Listesi

- [ ] `katkida-bulunma/DELIL_SABLONU.md` yapısına uyuldu.
- [ ] Kur'an referans katmanı, Risale-i Nur şerhi, klasik literatür notu ve derleyici notu ayrıldı.
- [ ] Yeni eklenen her `Sure:Ayet` referansı `kaynakca/ayet-ve-sure-haritasi.md` tablosuna sure sırasıyla işlendi.
- [ ] Zorlama bilimsel eşleştirme (*konkordizm*) veya kaynaksız iddia bulunmuyor.
- [ ] `python scripts/check-refs.py --stats` ve `python -m unittest discover -s scripts -p "test_*.py"` hatasız geçti.
