#include "AudioGenSynth.h"
#include <stdio.h>
#include <math.h>
std::vector<int16_t> CIKIS;
const float SR = AUDIO_SAMPLE_RATE_EXACT;
void blok(AudioGenSynth &s, float saniye) { int n = (int)(saniye * SR / AUDIO_BLOCK_SAMPLES); for (int i=0;i<n;i++) s.update(); }
void wav(const char *ad) {
  FILE *f = fopen(ad, "wb"); int n = CIKIS.size(); int sr = 44118;
  int bayt = n*2; int b;
  fwrite("RIFF",1,4,f); b=36+bayt; fwrite(&b,4,1,f); fwrite("WAVEfmt ",1,8,f);
  b=16; fwrite(&b,4,1,f); short s=1; fwrite(&s,2,1,f); s=1; fwrite(&s,2,1,f);
  fwrite(&sr,4,1,f); b=sr*2; fwrite(&b,4,1,f); s=2; fwrite(&s,2,1,f); s=16; fwrite(&s,2,1,f);
  fwrite("data",1,4,f); fwrite(&bayt,4,1,f); fwrite(CIKIS.data(),2,n,f); fclose(f);
}
// bir aralıktaki frekansı sıfır geçişlerinden ölç, tepe değeri de ver
void olc(const char *ad, size_t bas, size_t son) {
  int gecis=0; int tepe=0;
  for (size_t i=bas+1;i<son;i++) { if (CIKIS[i-1] < 0 && CIKIS[i] >= 0) gecis++; if (abs(CIKIS[i])>tepe) tepe=abs(CIKIS[i]); }
  printf("%-28s frekans≈%7.1f Hz  tepe=%5d (%.2f)\n", ad, gecis * SR / (son-bas), tepe, tepe/32767.0);
}
int main() {
  AudioGenSynth s;
  s.ayarla("seviye", 0.8f);
  const char *ad[] = {"", "testere", "üçgen", "kare", "sinüs"};
  // 1) her dalga 220 Hz, gürlük 1
  for (int d=1; d<=4; d++) {
    s.ayarla("dalga", d); s.frekans(220); s.gurluk(1);
    size_t a = CIKIS.size(); blok(s, 0.5); size_t b = CIKIS.size();
    char t[64]; snprintf(t, 64, "dalga %d (%s), 220 Hz", d, ad[d]); olc(t, a + (b-a)/2, b);
  }
  // 2) koma: segah 244.3 Hz (piyanoda yok)
  s.ayarla("dalga", 4); s.frekans(244.3f);
  { size_t a = CIKIS.size(); blok(s, 1.0); olc("sinüs, segah 244.3 Hz", a + 4410, CIKIS.size()); }
  // 3) zarf: gürlük 0 → bitis 300 ms sonra ses ~%37'ye inmeli (slide 1 zaman sabiti)
  s.gurluk(0); size_t k = CIKIS.size(); blok(s, 1.0);
  auto tepe_at = [&](size_t i0) { int t=0; for (size_t i=i0;i<i0+300 && i<CIKIS.size();i++) if (abs(CIKIS[i])>t) t=abs(CIKIS[i]); return t/32767.0; };
  printf("bitiş: 0 ms %.2f | 300 ms %.2f | 900 ms %.3f\n", tepe_at(k), tepe_at(k + (size_t)(0.3*SR)), tepe_at(k + (size_t)(0.9*SR)));
  // 4) atak 20 ms: gürlük 1 → 20 ms sonra ~%63
  s.gurluk(1); k = CIKIS.size(); blok(s, 0.3);
  printf("atak:  5 ms %.2f | 20 ms %.2f | 100 ms %.2f\n", tepe_at(k + (size_t)(0.005*SR)), tepe_at(k + (size_t)(0.02*SR)), tepe_at(k + (size_t)(0.1*SR)));
  // 5) filtre: testere 220 Hz, kesim 200 → tepe düşmeli
  s.ayarla("dalga", 1); s.ayarla("kesim", 12000); { size_t a=CIKIS.size(); blok(s,0.4); olc("testere, kesim 12000", a+8820, CIKIS.size()); }
  s.ayarla("kesim", 200); { size_t a=CIKIS.size(); blok(s,0.4); olc("testere, kesim 200", a+8820, CIKIS.size()); }
  wav("gen_synth_test.wav");
  printf("WAV: %zu örnek\n", CIKIS.size());
}
