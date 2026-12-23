/*
  AudioGenSynth – Bağlama Synth'in ses motoru (Teensy ses nesnesi)
  ----------------------------------------------------------------
  Bu dosya, Max gen~'de tasarlanan yamanın (baglama_synth) C++'a ELLE
  aktarılmış hâlidir. Algoritma gen~ yamasıyla birebir aynıdır:

    gen~ yaması                         bu dosyada
    -------------------------------     ------------------------------------
    in 1 (frekans, Hz)                  frekans(hz)
    in 2 (gürlük, 0–1)                  gurluk(g)
    phasor                              faz_ (0 → 1 rampa)
    * 2, - 1  (testere)                 testere = faz * 2 - 1
    abs, * 2, - 1  (üçgen)              fabsf(testere) * 2 - 1
    > 0.5, * 2, - 1  (kare)             (faz > 0.5) * 2 - 1
    cycle  (sinüs)                      cosf(2π · faz)
    selector 4 + param dalga            switch (dalga)
    history + mix + param kesim         filtre_ += a · (x - filtre_)
      a = 1 - e^(-2π · kesim / sr)        (a, kesim değişince hesaplanır)
    slide + mstosamps + atak/bitis      zarf_ += (hedef - zarf_) / süre
    * param seviye, clip -1 1           çıkış

  Max'te lisanslı bilgisayarda "exportcode" yapılınca bu dosyanın yerine
  gen~'in kendi ürettiği kod konacak; ayarla(), frekans(), gurluk()
  aynı kalacağı için programın geri kalanı değişmeyecek.
*/
#pragma once
#include <Arduino.h>
#include <AudioStream.h>
#include <math.h>
#include <string.h>

class AudioGenSynth : public AudioStream {
public:
  // Girişi yok (frekans ve gürlük kodla verilir), tek çıkışı var.
  AudioGenSynth() : AudioStream(0, NULL) {
    ayarla("dalga", 1);
    ayarla("kesim", 3000);
    ayarla("atak", 20);
    ayarla("bitis", 300);
    ayarla("seviye", 0.8f);
  }

  // gen~'deki in 1: çalınacak frekans (Hz). Yuvarlanmaz, komalar korunur.
  void frekans(float hz) {
    if (hz < 0) hz = 0;
    hz_ = hz;
  }

  // gen~'deki in 2: gürlük, 0–1 arası. 0 olunca ses "bitis" süresinde kapanır.
  void gurluk(float g) {
    if (g < 0) g = 0;
    if (g > 1) g = 1;
    gurluk_ = g;
  }

  // gen~'deki param'lar: dalga, kesim, atak, bitis, seviye.
  // Max'teki "prepend kesim" mesajının karşılığı: synth.ayarla("kesim", 3000)
  bool ayarla(const char *ad, float deger) {
    if (strcmp(ad, "dalga") == 0) {
      int d = (int)(deger + 0.5f);              // 1 testere, 2 üçgen, 3 kare, 4 sinüs
      dalga_ = d < 1 ? 1 : (d > 4 ? 4 : d);
    } else if (strcmp(ad, "kesim") == 0) {
      kesim_ = sinirla(deger, 20, 12000);       // filtre kesim frekansı (Hz)
      a_ = 1.0f - expf(-2.0f * (float)M_PI * kesim_ / AUDIO_SAMPLE_RATE_EXACT);
    } else if (strcmp(ad, "atak") == 0) {
      atak_ = sinirla(deger, 1, 5000);          // açılma süresi (ms)
      yukari_ = ornek(atak_);                   // mstosamps
    } else if (strcmp(ad, "bitis") == 0) {
      bitis_ = sinirla(deger, 1, 5000);         // kapanma süresi (ms)
      asagi_ = ornek(bitis_);                   // mstosamps
    } else if (strcmp(ad, "seviye") == 0) {
      seviye_ = sinirla(deger, 0, 1);           // ana ses seviyesi
    } else {
      return false;                             // böyle bir param yok
    }
    return true;
  }

  // Ses kütüphanesi bunu her 128 örnekte bir (≈ 2,9 ms) kendisi çağırır.
  virtual void update(void) {
    audio_block_t *blok = allocate();
    if (blok == NULL) return;

    const float artis = hz_ / AUDIO_SAMPLE_RATE_EXACT;   // phasor'un her örnekteki adımı
    const float a = a_, yukari = yukari_, asagi = asagi_, seviye = seviye_, hedef = gurluk_;
    const int dalga = dalga_;

    for (int i = 0; i < AUDIO_BLOCK_SAMPLES; i++) {
      // --- phasor: 0'dan 1'e çıkan rampa
      float p = faz_;
      faz_ += artis;
      if (faz_ >= 1.0f) faz_ -= 1.0f;

      // --- dalgalar ve selector 4
      float testere = p * 2.0f - 1.0f;
      float x;
      switch (dalga) {
        case 1:  x = testere; break;                                // testere
        case 2:  x = fabsf(testere) * 2.0f - 1.0f; break;           // üçgen
        case 3:  x = (p > 0.5f ? 1.0f : 0.0f) * 2.0f - 1.0f; break; // kare
        default: x = cosf(2.0f * (float)M_PI * p); break;           // sinüs (cycle)
      }

      // --- filtre: history + mix (tek kutuplu alçak geçiren)
      filtre_ += a * (x - filtre_);

      // --- zarf: slide (yükselirken atak, alçalırken bitiş süresi)
      float sure = (hedef > zarf_) ? yukari : asagi;
      zarf_ += (hedef - zarf_) / sure;

      // --- çıkış: filtreli ses × zarf × seviye, sonra clip -1 1
      float y = filtre_ * zarf_ * seviye;
      if (y > 1.0f) y = 1.0f;
      if (y < -1.0f) y = -1.0f;
      blok->data[i] = (int16_t)(y * 32767.0f);
    }
    transmit(blok);
    release(blok);
  }

  // Serial Monitor'de göstermek için ayarların şu anki değerleri
  int dalga() const { return dalga_; }
  float kesim() const { return kesim_; }
  float atak() const { return atak_; }
  float bitis() const { return bitis_; }
  float seviye() const { return seviye_; }

private:
  static float sinirla(float v, float lo, float hi) { return v < lo ? lo : (v > hi ? hi : v); }
  static float ornek(float ms) {                      // gen~'deki mstosamps
    float n = ms * AUDIO_SAMPLE_RATE_EXACT / 1000.0f;
    return n < 1.0f ? 1.0f : n;
  }

  // Ayarlar (loop'tan değişir, ses işlerken okunur)
  volatile float hz_ = 220.0f, gurluk_ = 0.0f;
  volatile int dalga_ = 1;
  volatile float kesim_ = 3000.0f, atak_ = 20.0f, bitis_ = 300.0f, seviye_ = 0.8f;
  volatile float a_ = 0.35f, yukari_ = 882.0f, asagi_ = 13235.0f;

  // Sesin hafızası (gen~'deki phasor, history ve slide'ın iç durumu)
  float faz_ = 0.0f, filtre_ = 0.0f, zarf_ = 0.0f;
};
