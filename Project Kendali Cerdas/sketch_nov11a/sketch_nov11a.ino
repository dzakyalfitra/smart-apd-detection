int ledGreen = 2;  // Green LED pin
int ledRed = 3;     // Red LED pin
int buzzer = 4;     // Buzzer pin

char receivedData = '0';       // Variable to store incoming data from Python
char lastData = '0';           // To track the last processed command
unsigned long previousMillis = 0; // To track time for blinking
unsigned long stopBlinkingMillis = 0; // To track time for stopping blinking
const unsigned long interval = 500; // Interval for blinking (in milliseconds)
const unsigned long blinkingDuration = 5000; // Duration to keep blinking after `'2'` is gone

bool blinkState = false;   // State to track LED and buzzer on/off during blinking
bool keepBlinking = false; // Flag to continue blinking for a set duration

void setup() {
  pinMode(ledGreen, OUTPUT);
  pinMode(ledRed, OUTPUT);
  pinMode(buzzer, OUTPUT);
  Serial.begin(9600); // Initialize serial communication
}

void loop() {
  // Check if new data is available
  while (Serial.available() > 0) {
    receivedData = Serial.read(); // Read the latest data from the buffer
  }

  // Only act on new data if it differs from the last processed command
  if (receivedData != lastData) {
    lastData = receivedData; // Update the last processed command

    // Process the new command
    if (receivedData == '1') {
      // APD complete - Green LED ON, others OFF
      digitalWrite(ledGreen, HIGH);
      digitalWrite(ledRed, LOW);
      digitalWrite(buzzer, LOW);
      blinkState = false;  // Stop blinking
      keepBlinking = false; // Reset keep blinking flag
    } else if (receivedData == '2') {
      // APD incomplete - Start blinking red LED and buzzer
      blinkState = true;
      keepBlinking = false; // Reset keep blinking flag
    } else if (receivedData == '0') {
      // No detection - If blinking, start the countdown timer
      if (blinkState) {
        stopBlinkingMillis = millis(); // Start the timer
        keepBlinking = true; // Enable countdown-based blinking
      } else {
        // Turn off everything immediately if not already blinking
        digitalWrite(ledGreen, LOW);
        digitalWrite(ledRed, LOW);
        digitalWrite(buzzer, LOW);
        blinkState = false;
        keepBlinking = false;
      }
    }
  }

  // Handle blinking if required
  if (blinkState || keepBlinking) {
    unsigned long currentMillis = millis();

    // Handle regular blinking
    if (currentMillis - previousMillis >= interval) {
      previousMillis = currentMillis;
      digitalWrite(ledRed, !digitalRead(ledRed)); // Toggle red LED
      digitalWrite(buzzer, !digitalRead(buzzer)); // Toggle buzzer
    }

    // Check if it's time to stop blinking
    if (keepBlinking && (currentMillis - stopBlinkingMillis >= blinkingDuration)) {
      digitalWrite(ledRed, LOW);
      digitalWrite(buzzer, LOW);
      blinkState = false;
      keepBlinking = false; // Stop the countdown
    }
  }
}
