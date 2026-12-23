// Seri haberleşme: buton durumunu bilgisayara gönder  (Video 2, 01:44)
// Basılıyken 1, değilken 0 gönderir. Serial Monitor'de ya da Max'te okunur.

int ledPin = 13;
int buttonPin = 2;
int buttonState = 0;

void setup() {
  Serial.begin(9600);                 // seri haberleşmeyi başlat (9600 baud)
  pinMode(ledPin, OUTPUT);
  pinMode(buttonPin, INPUT_PULLUP);
}

void loop() {
  buttonState = digitalRead(buttonPin);
  if (buttonState == LOW) {           // basılı
    digitalWrite(ledPin, HIGH);
    Serial.println(1);                // "1" yaz ve satırı bitir
  } else {                            // basılı değil
    digitalWrite(ledPin, LOW);
    Serial.println(0);                // "0" yaz ve satırı bitir
  }
  delay(20);   // Teensy çok hızlı: saniyede 50 satır yeter, Max boğulmasın
}
