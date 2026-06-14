import cv2
import numpy as np
import serial  # For serial communication
from ultralytics import YOLO
import time

# Initialize the YOLO model with pretrained weights
model = YOLO("D:/USK/Kendali Cerdas/Project Kendali Cerdas/best.pt")

# Initialize serial communication with Arduino (change 'COM7' to match your port)
arduino = serial.Serial('COM7', 9600, timeout=1)
time.sleep(2)  # Allow Arduino time to initialize

# Start capturing video from the webcam
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Could not read frame.")
        break
    
    # Convert the frame to RGB (YOLO models expect RGB images)
    image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # Run YOLO detection on the frame
    results = model(image_rgb)

    # Initialize variable to track APD status
    apd_complete = 0  # Assume no APD detected (0 means "none" state)

    # Process detections and determine APD status
    for result in results:
        if hasattr(result, 'boxes'):
            for box in result.boxes:
                class_id = int(box.cls.item())  # Convert class ID tensor to int
                confidence = float(box.conf.item())  # Convert confidence tensor to float
                # Extract bounding box coordinates
                x1, y1, x2, y2 = [int(coord.item()) for coord in box.xyxy[0]]

                # Determine class label and confidence threshold
                label = model.names[class_id]
                if confidence > 0.5:  # Adjust confidence threshold if needed
                    if label == "Coverall":
                        apd_complete = 1  # 1 indicates APD is complete (green LED)
                    elif label == "Without_Coverall":
                        apd_complete = 2  # 2 indicates APD is incomplete (red LED + buzzer)

                    # Draw bounding box and label on the frame
                    color = (0, 255, 0) if label == "Coverall" else (0, 0, 255)
                    cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                    cv2.putText(frame, f"{label}: {confidence:.2f}", (x1, y1 - 10), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
    
    # Send data to Arduino based on APD status
    if apd_complete == 1:
        arduino.write(b'1')  # Send '1' for APD complete (green LED)
    elif apd_complete == 2:
        arduino.write(b'2')  # Send '2' for APD incomplete (red LED and buzzer)
    else:
        arduino.write(b'0')  # Send '0' for no detection (turn off LEDs)

    # Display the frame with detections
    cv2.imshow('Object Detection', cv2.resize(frame, (800, 600)))
    
    # Break the loop if 'q' is pressed
    if cv2.waitKey(10) & 0xFF == ord('q'):
        break

# Release the video capture object and close all windows
cap.release()
cv2.destroyAllWindows()
arduino.close()
