#include "AudioGenSynth.h"
#include <stdio.h>
std::vector<int16_t> CIKIS;
const float SR = AUDIO_SAMPLE_RATE_EXACT;
int main() {
  AudioGenSynth s;
  s.ayarla("seviye", 0.5f);
  const float EZGI[] = {220.0f, 244.3f, 260.8f, 293.3f, 260.8f, 244.3f, 220.0f, 0.0f};
  int dalga = 1, adim = 0;
  int blok450 = (int)(0.45f * SR / AUDIO_BLOCK_SAMPLES);
  for (int tur = 0; tur < 4 * 8; tur++) {            // otomatik test: 4 dalga × 8 adım
    float hz = EZGI[adim];
    if (hz > 0) { s.frekans(hz); s.gurluk(0.8f); }
    else { s.gurluk(0); dalga = dalga % 4 + 1; s.ayarla("dalga", dalga); }
    adim = (adim + 1) % 8;
    for (int i = 0; i < blok450; i++) s.update();
  }
  s.gurluk(0); for (int i = 0; i < 400; i++) s.update();
  FILE *f = fopen("teensy_synth_onizleme.wav", "wb"); int n = CIKIS.size(), sr = 44118, bayt = n*2, b; short h;
  fwrite("RIFF",1,4,f); b=36+bayt; fwrite(&b,4,1,f); fwrite("WAVEfmt ",1,8,f); b=16; fwrite(&b,4,1,f);
  h=1; fwrite(&h,2,1,f); fwrite(&h,2,1,f); fwrite(&sr,4,1,f); b=sr*2; fwrite(&b,4,1,f); h=2; fwrite(&h,2,1,f); h=16; fwrite(&h,2,1,f);
  fwrite("data",1,4,f); fwrite(&bayt,4,1,f); fwrite(CIKIS.data(),2,n,f); fclose(f);
  printf("%.1f saniye\n", n / SR);
}
