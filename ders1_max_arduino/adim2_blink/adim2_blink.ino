// Hello blinking light!  (Video 1, 09:17)
// Teensy'nin kart üstündeki LED'i (pin 13) kısa yanar, uzun söner.
// Değişken adları videodakiyle aynı; takip etmesi kolay olsun.

int ledPin = 13;   // LED'in pini: Teensy'de de 13

void setup() {
  pinMode(ledPin, OUTPUT);     // pin 13 bir çıkış (dışarı veri veriyoruz)
}

void loop() {
  digitalWrite(ledPin, HIGH);  // LED'i yak (pine 3,3 V ver)
  delay(100);                  // 100 ms bekle
  digitalWrite(ledPin, LOW);   // LED'i söndür (0 V)
  delay(500);                  // 500 ms bekle, sonra loop baştan başlar
}
