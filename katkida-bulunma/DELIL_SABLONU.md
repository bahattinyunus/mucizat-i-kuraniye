# Delil Modülü Şablonu

> Bu şablon, depoya eklenecek her yeni delil modülünde **Kur'an lafzı/meali**, **Risale-i Nur şerhi**, **klasik literatür notu** ve **derleyici yorumu** arasındaki sınırı korumak için kullanılır.

| Alan | Değer |
| :--- | :--- |
| **Modül** | `docs/XX-konu-adi.md` |
| **Ana Eksen** | (Örn: Belagat ve Fesahat / Câmi'iyet / İhbar-ı Gaybî / Şebabet / Terbiye / Kâinat) |
| **25. Söz / Külliyat Karşılığı** | (Örn: 25. Söz, Üçüncü Şuâ; İşârâtü'l-İ'câz) |
| **Durum** | Taslak / İncelemede / Doğrulandı |

---

## 1. Temel İddia ve Mesele Çerçevesi

- **Ana Soru:** Bu modül hangi soruyu veya itirazı yanıtlıyor?
- **Temel İddia:** Öz, net ve ölçülebilir biçimde delilin neyi ispat ettiğini yazın.
- **Kapsam Sınırı:** Bu modülün doğrudan iddia etmediği (örn. zorlama bilimsel eşleştirme veya tarihî kesinlik sınırı) hususları kısaca belirtin.

---

## 2. Kur'an Referans Katmanı

> Bu bölümde yalnızca ilgili ayetlerin **Sure:Ayet** numaraları, bağlamları ve kısa meal özetleri yer alır. Şerh ve yorum bu alana karıştırılmaz.

| Sure:Ayet | Sure Adı | Meal Özeti / Ana Vurgu | Tarihî / Metin İçi Bağlam |
| :--- | :--- | :--- | :--- |
| `X:Y` | Örnek Sure | Ayetin temel vurgusu (özet meal) | Mekkî/Medenî bağlam ve hitap muhatabı |

> *Örnek Alıntı Formatı:* **Sure Adı `X:Y`:** "Meal özeti veya ilgili ibarenin açık ifadesi." *(Ayet metni ile yorumun karışmaması için yalnızca tırnak içi özet/meal verilir.)*

---

## 3. Risale-i Nur Şerh Katmanı

> "Risale'de geçiyor" ifadesi yeterli değildir. Her atıfta **Eser Adı + Söz/Mektup/Şuâ/Lem'a numarası + alt bölüm (Makam, Şuâ, Şule, Nur, Nükte, Esas veya Fıkra)** belirtilir.

- **Ana Dayanak:** *Eser Adı* — *Bölüm No* (*Alt Bölüm / Şuâ / Nur*).
- **Tahlil / Özet Şerh:** İlgili bölümün temel istidlâl zincirini (öncül → temsil/kıyas → sonuç) maddeler halinde özetleyin.
- **Tamamlayıcı Külliyat Atıfları:** Varsa destekleyici diğer Risale-i Nur bölümleri.

---

## 4. Mizan ve Muvazene

| Karşılaştırma Ölçütü | Beşer Kelamı / Alternatif Yaklaşım | Kur'anî Yaklaşım / Delil |
| :--- | :--- | :--- |
| Ölçüt 1 | Beşerî veya muhalif perspektifin sınırı | Kur'an'ın ortaya koyduğu denge/fark |
| Ölçüt 2 | ... | ... |

---

## 5. Klasik Belagat ve Tefsir Notu

- **İlgili Kavramlar:** (Örn: *nazm*, *îcâz*, *fesahat*, *muvafakat*, *işârî mana*)
- **Literatür Köprüsü:** Cürcânî, Sekkâkî, Bâkıllânî, Hattâbî, Rummânî, Zemahşerî veya ilgili tefsir usulü kaynaklarındaki karşılığı.

---

## 6. Derleyici Notu ve Metodolojik Sınırlar

> Bu bölüm açıkça **derleyici/araştırmacı notu** olarak işaretlenir; Kur'an hükmü veya doğrudan Risale-i Nur metni yerine geçmez.

- Okuma rehberi, dikkat edilmesi gereken yaygın yanılgılar ve açık araştırma soruları.
- *Hidayet vs. Fen* uyarısı (özellikle kâinat ve tarihî haber modüllerinde).

---

## 7. İlgili Modüller ve Kaynakça

- **Önceki / Sonraki Modül:** `[docs/XX-...md](XX-...md)`
- **İndeks Bağlantıları:** [Risale-i Nur İndeksi](../kaynakca/risale-i-nur-indeksi.md) · [Ayet ve Sure Haritası](../kaynakca/ayet-ve-sure-haritasi.md) · [Klasik Belagat Notları](../kaynakca/klasik-belagat-notlari.md)
