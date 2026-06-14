int ledGreen = 10;  // Green LED pin
int ledRed = 9;     // Red LED pin
int buzzer = 8;     // Buzzer pin

void setup() {
  Serial.begin(9600);
  pinMode(ledGreen, OUTPUT);
  pinMode(ledRed, OUTPUT);
  pinMode(buzzer, OUTPUT);
}

void loop() {
  if (Serial.available() > 0) {
    char apdStatus = Serial.read();  // Read signal from Python script

    if (apdStatus == '1') {
      // APD is complete, turn on green LED and turn off red LED/buzzer
      digitalWrite(ledGreen, HIGH);
      digitalWrite(ledRed, LOW);
      digitalWrite(buzzer, LOW);
    } else if (apdStatus == '2') {
      // APD is incomplete, turn on red LED and activate buzzer
      digitalWrite(ledGreen, LOW);
      digitalWrite(ledRed, HIGH);
      digitalWrite(buzzer, HIGH);
    } else if (apdStatus == '0') {
      digitalWrite(ledGreen, LOW);
      digitalWrite(ledRed, LOW);
      digitalWrite(buzzer, LOW);      
    }
  }
}
