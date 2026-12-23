# baglama_synth.maxpat – gen~ synth

Max 8 veya 9 ile aç. PDF'teki Bölüm 1'in (Adım 1–6) hazır hâli.

## Ana patch (açınca gördüğün)
- **NEKTAR:** `notein` → `mtof` → `sig~` → gen~ sol giriş (frekans). Hız → `/ 127.` → `sig~` → gen~ sağ giriş (gürlük). Tuşu bırakınca hız 0 olur, ses susar.
- **KLAVYESİZ TEST:** `440`'a sonra `1`'e tıkla → ses çalar. `0` → susar.
- **AYARLAR:** 5 sayı kutusu → `prepend <ad>` → `s ayar` → `r ayar` → gen~. Açılışta başlangıç değerleri yüklenir.
- **ÇIKIŞ:** `ezdac~` (tıklayınca ses açılır) ve `scope~`.
- **DIŞA AKTARMA:** gen~'i seç → Inspector → `exportfolder` = `gen_export`. Sonra `exportcode` mesajına tıkla.

## gen~ içi (gen~'e çift tıkla)
| Adım | Nesneler | Ne yapar |
|---|---|---|
| 1 Dalgalar | `phasor`, `* 2`, `- 1`, `abs`, `> 0.5`, `cycle`, `selector 4` | 4 dalga üretir, `dalga` param'ı birini seçer |
| 2 Filtre | `samplerate`, `exp`, `!- 1`, `history`, `mix` | Tek kutuplu alçak geçiren. Katsayı = 1 − e^(−2π·kesim/sr) |
| 3 Zarf | `mstosamps`, `slide` | Gürlüğü atak/bitiş süresiyle yumuşatır |
| 4 Çıkış | `*`, `*`, `clip -1 1`, `out 1` | ses × zarf × seviye |

param'lar: `dalga` (1–4), `kesim` (20–12000 Hz), `atak` / `bitis` (1–5000 ms), `seviye` (0–1).

## Kontrol et
- Max Console'da kırmızı hata var mı?
- Testere sesi parlak, sinüs yumuşak mı? `kesim`'i 200'e indirince ses boğuklaşıyor mu?
- Tezin için gen~ içinin ekran görüntüsünü al.

---

# baglama_synth_demo.maxpat – Max prototipi (hocaya gösterim)

Çalışan test patch'indeki gen~ synth aynen kullanılır. Üstüne çalgı modu eklendi.

1. **Mod:** `1` = Çalgı (bağlama), `2` = Klavye (Nektar). Açılışta çalgı modu seçilidir.
2. **Çalgı modu:** `adc~` → `fzero~` (perde, Hz) ve `peakamp~` (gürlük) → gen~.
   - Ekranda ölçülen **Hz**, en yakın **nota** ve **cent sapması** görünür (komalı perdelerde ± cent).
   - **12 tona yuvarla** kutusu: KAPALI = komalar korunur (tez noktası), AÇIK = piyano gibi 12 ton.
   - Ayarlar: giriş kazancı, hassasiyet, kapı eşiği (gürültü kapısı).
3. **Klavye modu:** `notein` → `mtof` → gen~ (test patch'iyle aynı).
4. **Ses motoru:** gen~ + ayarlar (dalga, kesim, atak, bitis, seviye) + `exportcode`.

Hazırlık: UMC22'yi USB ile bilgisayara bağla, piezo 2. girişte (INST). Max: Options > Audio Status →
giriş ve çıkış aygıtı UMC22. Mac mikrofon izni sorarsa izin ver. Hoparlör düğmesine (ezdac~) tıkla.
`kaynak/demo_uret.py` bu patch'i üretir.

---

# ders1_teensy_max.maxpat – Ders 1: Teensy'den Max'e veri

İki videonun (oliver thurley, *Max + Arduino* 1. ve 2. bölüm) Teensy'ye uyarlanmış hâli. Adım adım anlatım:
`docs/ders_max_teensy.pdf`. Teensy kodları: `ders1_max_arduino/adim2_blink`, `adim4_buton`, `adim5_seri`,
`adim8_uc_deger` (bu patch sonuncusuyla çalışır).

Teensy her 20 ms'de bir `0 127 254` gibi bir satır gönderir (buton, A2 sensör, sensör × 2). Max'te `[serial]` bu
satırı harf harf alır: `sel 10 13` (satır sonu) → `zl group` (harfleri topla) → `itoa` (yazıya çevir) →
`fromsymbol` (sayılara çevir) → `unpack 0 0 0`. Buton `cycle~`'ı açıp kapatır (videodaki gibi) ve `s mod` ile demo
patch'in modunu değiştirir. Son üründe bilgisayar yok; bu bağlantı geliştirme ve ölçüm içindir.
`kaynak/ders1_uret.py` bu patch'i üretir.
