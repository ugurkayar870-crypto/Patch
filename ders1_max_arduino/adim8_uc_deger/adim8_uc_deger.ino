// Birden çok değer: buton, sensör, sensör × 2  (Video 2, 11:48 – 17:37)
// Her satır üç sayı, aralarında boşluk:  örnek  0 127 254
// Max'te: serial → sel 10 13 → zl group → itoa → fromsymbol → unpack 0 0 0

int ledPin = 13;
int buttonPin = 2;
int buttonState = 0;
int sensorPin = A2;    // bizim analog giriş (videoda A0)
int sensorVal = 0;

void setup() {
  Serial.begin(9600);
  pinMode(ledPin, OUTPUT);
  pinMode(buttonPin, INPUT_PULLUP);
}

void loop() {
  // 1) buton: basılıysa 1, değilse 0
  if (digitalRead(buttonPin) == LOW) {
    buttonState = 1;
    digitalWrite(ledPin, HIGH);
  } else {
    buttonState = 0;
    digitalWrite(ledPin, LOW);
  }

  // 2) sensör: A2'deki gerilim → 0–1023 → 0–255
  sensorVal = analogRead(sensorPin);
  sensorVal = map(sensorVal, 0, 1023, 0, 255);

  // 3) üç değeri tek satırda gönder
  Serial.print(buttonState);    // 1. değer: buton
  Serial.print(" ");
  Serial.print(sensorVal);      // 2. değer: sensör (A2)
  Serial.print(" ");
  Serial.print(sensorVal * 2);  // 3. değer: sensörün iki katı (videodaki örnek)
  Serial.println();             // satır sonu: Max satırı buradan ayırır
  delay(20);
}
