/*
  Bağlama Synth – Aşama 2b: gen~ synth Teensy'de
  -----------------------------------------------
  Ne yapar:
    - Max gen~'de tasarlanan synth'i (AudioGenSynth.h) Teensy'de çalar.
    - Nektar takılı değilse kendi kendine kısa bir ezgi çalar (otomatik test).
      Ezgide piyanoda olmayan bir perde var: Si koma bemol (segah).
      Her turda dalga değişir: testere → üçgen → kare → sinüs.
    - Nektar'da bir tuşa basınca otomatik test durur, synth klavyeyle çalınır.
      Pot ve faderlerin CC numaraları Serial Monitor'e yazılır (not al!).

  Max'teki karşılıklar:
    AudioGenSynth        = gen~ @exportname baglama_synth
    synth.frekans(hz)    = mtof → sig~ → gen~ sol giriş
    synth.gurluk(g)      = hız / 127 → sig~ → gen~ sağ giriş
    synth.ayarla(ad, d)  = prepend ad → s ayar / r ayar → gen~
    AudioOutputI2S       = ezdac~ (ses PCM5102A'dan çıkar)
    AudioConnection      = patch kablosu

  Gerekenler: PCM5102A bağlı (K3–K8). Nektar için USB HOST telleri lehimli.
*/

#include <Audio.h>
#include <USBHost_t36.h>
#include "AudioGenSynth.h"

// ---- Ses nesneleri ve kablolar
AudioGenSynth   synth;                       // gen~ synth (elle aktarılmış hâli)
AudioOutputI2S  cikis;                       // PCM5102A'ya giden ses
AudioConnection kablo1(synth, 0, cikis, 0);  // synth → sol kanal
AudioConnection kablo2(synth, 0, cikis, 1);  // synth → sağ kanal

// ---- Nektar (USB host)
USBHost    usb;
USBHub     hub1(usb);
MIDIDevice nektar(usb);

// ---- Basılı tuşlar (tek sesli synth: en son basılan tuş çalar)
const int YIGIN_BOYU = 10;
byte yigin[YIGIN_BOYU];
int  yiginSayisi = 0;
bool klavyeKullanildi = false;   // Nektar'a bir kez basılınca otomatik test durur

float midiHz(byte nota) {        // Max'teki mtof
  return 440.0f * powf(2.0f, (nota - 69) / 12.0f);
}

void notaBasildi(byte kanal, byte nota, byte hiz) {
  if (hiz == 0) {                // bazı klavyeler bırakmayı "hız 0" olarak gönderir
    notaBirakildi(kanal, nota, 0);
    return;
  }
  klavyeKullanildi = true;
  // aynı nota zaten varsa çıkar, sonra en üste koy
  for (int i = 0; i < yiginSayisi; i++) {
    if (yigin[i] == nota) {
      for (int j = i; j < yiginSayisi - 1; j++) yigin[j] = yigin[j + 1];
      yiginSayisi--;
      break;
    }
  }
  if (yiginSayisi < YIGIN_BOYU) yigin[yiginSayisi++] = nota;
  synth.frekans(midiHz(nota));
  synth.gurluk(hiz / 127.0f);    // Max'teki / 127.
  Serial.printf("Nota %d basıldı (hız %d, %.1f Hz)\n", nota, hiz, midiHz(nota));
}

void notaBirakildi(byte kanal, byte nota, byte hiz) {
  for (int i = 0; i < yiginSayisi; i++) {
    if (yigin[i] == nota) {
      for (int j = i; j < yiginSayisi - 1; j++) yigin[j] = yigin[j + 1];
      yiginSayisi--;
      break;
    }
  }
  if (yiginSayisi > 0) {
    synth.frekans(midiHz(yigin[yiginSayisi - 1]));  // hâlâ basılı bir tuş varsa ona dön
  } else {
    synth.gurluk(0);             // hiç tuş kalmadı: ses "bitis" süresinde kapanır
  }
}

void kontrolDegisti(byte kanal, byte cc, byte deger) {
  // Şimdilik sadece yazdırıyoruz: hangi pot hangi numara, not al.
  Serial.printf("CC %d = %d (kanal %d)\n", cc, deger, kanal);
}

// ---- Otomatik test ezgisi (Hz). Frekanslar notaya yuvarlanmadı.
// La 220 · Si koma bemol (segah, La'dan 8 koma yukarı) 244.3 · Do 260.8 · Re 293.3
const float EZGI[] = {220.0f, 244.3f, 260.8f, 293.3f, 260.8f, 244.3f, 220.0f, 0.0f};
const int   EZGI_BOYU = sizeof(EZGI) / sizeof(EZGI[0]);
const char *DALGA_ADI[] = {"", "testere", "üçgen", "kare", "sinüs"};
int ezgiAdimi = 0;
int dalga = 1;
elapsedMillis zaman;

void setup() {
  Serial.begin(9600);
  AudioMemory(10);               // ses blokları için bellek

  usb.begin();
  nektar.setHandleNoteOn(notaBasildi);
  nektar.setHandleNoteOff(notaBirakildi);
  nektar.setHandleControlChange(kontrolDegisti);

  // gen~'deki başlangıç değerleri
  synth.ayarla("dalga", 1);
  synth.ayarla("kesim", 3000);
  synth.ayarla("atak", 20);
  synth.ayarla("bitis", 300);
  synth.ayarla("seviye", 0.5f);  // kulak için biraz kısık başlıyoruz

  pinMode(LED_BUILTIN, OUTPUT);
  Serial.println("Asama 2b: gen~ synth hazir. Nektar'a basana kadar otomatik test calar.");
}

void loop() {
  usb.Task();
  nektar.read();                 // gelen MIDI mesajlarını işle

  // Otomatik test: Nektar'a hiç basılmadıysa ezgiyi çal
  if (!klavyeKullanildi && zaman >= 450) {
    zaman = 0;
    float hz = EZGI[ezgiAdimi];
    if (hz > 0) {
      synth.frekans(hz);
      synth.gurluk(0.8f);
      Serial.printf("Otomatik test: %s, %.1f Hz\n", DALGA_ADI[dalga], hz);
    } else {
      synth.gurluk(0);           // tur sonunda kısa bir sessizlik
      dalga = dalga % 4 + 1;     // sonraki turda başka dalga
      synth.ayarla("dalga", dalga);
    }
    ezgiAdimi = (ezgiAdimi + 1) % EZGI_BOYU;
    digitalWrite(LED_BUILTIN, !digitalRead(LED_BUILTIN));  // her notada LED yanıp söner
  }
}
