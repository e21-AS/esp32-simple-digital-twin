void setup() {
  Serial.begin(115200);
  pinMode(2, OUTPUT);
  Serial.println("ESP32 - starting initialisation...");
}

void loop() {
  digitalWrite(2, HIGH);
  Serial.println("LED=ON");    // change the LED status
  delay(500);

  digitalWrite(2, LOW);
  Serial.println("LED=OFF");   // change the LED status
  delay(500);
}