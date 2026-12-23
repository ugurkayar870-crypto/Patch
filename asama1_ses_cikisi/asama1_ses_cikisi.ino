/*
  Bağlama Synth – Aşama 1: Ses çıkışı testi
  -----------------------------------------
  Ne yapar: Teensy 440 Hz'lik bir sinüs (La notası) üretir ve I2S üzerinden
  PCM5102A DAC modülüne gönderir. PCM5102A bu dijital sesi kulaklığın
  duyabileceği analog sese çevirir.

  Bağlantılar (devre_kurulumu.pdf, Bölüm 7):
    Teensy VIN → PCM VIN        Teensy GND → PCM GND
    Teensy 21  → PCM BCK        Teensy 20  → PCM LCK
    Teensy 7   → PCM DIN        Teensy GND → PCM SCK

  Beklenen: Kulaklıkta sürekli bir "dııııt" sesi. Kartın üstündeki LED
  saniyede bir kez yanıp söner (program çalışıyor demek).
*/

#include <Audio.h>

// ---- Ses nesneleri (Max'teki kutular gibi) ----
AudioSynthWaveformSine sinus;   // sinüs üreteci: Max'teki cycle~ gibi
AudioOutputI2S         cikis;   // I2S çıkışı: pin 7 (veri), 20 (LRCLK), 21 (BCLK)

// ---- Bağlantılar (Max'teki patch kabloları) ----
AudioConnection kablo1(sinus, 0, cikis, 0);   // sinüs → sol kanal
AudioConnection kablo2(sinus, 0, cikis, 1);   // sinüs → sağ kanal

void setup() {
  // Ses kütüphanesi sesi 128 örneklik bloklar hâlinde işler (44,1 kHz'de bir blok ≈ 2,9 ms).
  // AudioMemory bu bloklar için bellek ayırır; bu test için 10 blok fazlasıyla yeter.
  AudioMemory(10);

  sinus.frequency(440);   // frekans: 440 Hz = La notası
  sinus.amplitude(0.3);   // seviye: 0 ile 1 arası. Kulak için düşük başlıyoruz.

  pinMode(LED_BUILTIN, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  // LED saniyede bir yanıp söner: program çalışıyor.
  digitalWrite(LED_BUILTIN, HIGH);
  delay(500);
  digitalWrite(LED_BUILTIN, LOW);
  delay(500);

  // Serial Monitor'de ses işlemenin işlemciyi ne kadar kullandığı görünür.
  Serial.print("Asama 1 calisiyor. Islemci kullanimi: %");
  Serial.println(AudioProcessorUsage());
}
