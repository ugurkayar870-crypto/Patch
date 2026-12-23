/*
  Ders 1 – Teensy'den Max'e veri göndermek (Max + Arduino)
  --------------------------------------------------------
  Ne yapar: Her 50 ms'de bir şu satırı USB'den gönderir:

      512 1.65 1
      |   |    └ buton: 1 = basılı değil, 0 = basılı
      |   └ A2'deki gerilim (volt)
      └ A2'nin ham değeri (0–1023)

  Bu satırı Arduino IDE'nin Serial Monitor'ünde okuyabilirsin. Max'te ise
  [serial] nesnesiyle okunur (ders1_teensy_max.maxpat).

  Max'teki karşılıklar:
    setup()            = loadbang (açılışta bir kez)
    loop() + delay(50) = metro 50 (sürekli tekrar)
    analogRead(A2)     = gerilimi sayıya çevirir (0–1023)
    digitalRead(2)     = toggle gibi: 0 ya da 1
    Serial.print       = print → Max Console (burada Serial Monitor)

  Bağlantı: A2 zaten giriş devresine bağlı (K9). Sessizken 1,65 V ≈ 512 okunmalı.
  "Buton": pin 2 = Teensy'nin solunda 4. sıra. 4a'ya bir kablo tak; kablonun
  boştaki ucunu sol − raya değdirince buton "basılmış" olur.
*/

const int BUTON = 2;

void setup() {
  Serial.begin(9600);
  pinMode(BUTON, INPUT_PULLUP);   // basılı değilken 1; GND'ye değince 0
  pinMode(LED_BUILTIN, OUTPUT);
}

void loop() {
  int ham = analogRead(A2);               // 0–1023
  float volt = ham * 3.3f / 1023.0f;      // volta çevir (3,3 V = 1023)
  int buton = digitalRead(BUTON);         // 1 ya da 0
  digitalWrite(LED_BUILTIN, buton == 0);  // butona basınca LED yanar

  Serial.print(ham);
  Serial.print(' ');
  Serial.print(volt, 2);
  Serial.print(' ');
  Serial.println(buton);                  // satır sonu: Max satırı buradan ayırır
  delay(50);
}
