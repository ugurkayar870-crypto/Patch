// Buton: basılıyken LED yanar  (Video 1, 28:14)
// Bizdeki fark: videodaki 10 kΩ'luk direncin işini Teensy'nin içindeki direnç
// (INPUT_PULLUP) görüyor. Butonun bir ucu pin 2'ye, öteki ucu GND'ye gider.
// Bu yüzden mantık ters: basılı değilken HIGH, basılıyken LOW okunur.

int ledPin = 13;
int buttonPin = 2;     // bizim buton pini (videoda 1, sonra 2)
int buttonState = 0;

void setup() {
  pinMode(ledPin, OUTPUT);
  pinMode(buttonPin, INPUT_PULLUP);   // giriş + iç direnç açık
}

void loop() {
  buttonState = digitalRead(buttonPin);   // pin 2'yi oku: HIGH ya da LOW
  if (buttonState == LOW) {               // LOW = basılı (GND'ye değiyor)
    digitalWrite(ledPin, HIGH);           // LED'i yak
  } else {                                // değilse
    digitalWrite(ledPin, LOW);            // LED'i söndür
  }
}
