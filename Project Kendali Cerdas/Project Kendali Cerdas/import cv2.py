import cv2
import numpy as np
from ultralytics import YOLO

# Initialize the YOLO model with pretrained weights
model = YOLO("D:/USK/Kendali Cerdas/Project Kendali Cerdas/best.pt")

# Constants for distance estimation (these are arbitrary, you'll need to calibrate for your setup)
KNOWN_WIDTH = 0.5  # Known width of object (in meters), adjust this value
FOCAL_LENGTH = 700  # Focal length of camera (in pixels), adjust for your camera

def estimate_distance(box_width):
    """
    Estimate distance based on the width of the bounding box and known object width.
    """
    return (KNOWN_WIDTH * FOCAL_LENGTH) / box_width

# Start capturing video from the webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open camera.")
    exit()

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        print("Error: Could not read frame.")
        break

    # Convert the frame to RGB (YOLO models typically expect RGB images)
    image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Run YOLO detection on the frame
    results = model(image_rgb)

    # Visualize the detections on the frame
    for result in results:
        boxes = result.boxes.xyxy  # Get bounding box coordinates
        confidences = result.boxes.conf  # Get confidences
        class_ids = result.boxes.cls  # Get class IDs

        # Draw bounding boxes and labels on the frame
        for box, confidence, class_id in zip(boxes, confidences, class_ids):
            x1, y1, x2, y2 = map(int, box)
            box_width = x2 - x1

            # Estimate distance
            distance = estimate_distance(box_width)

            # Create the label for the class and confidence
            label = f'{model.names[int(class_id)]}: {confidence:.2f}'
            distance_label = f'Distance: {distance:.2f}m'

            # Draw bounding box
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

            # Put the class label above the bounding box
            cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

            # Put the distance label just below the class label
            cv2.putText(frame, distance_label, (x1, y1 + 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    # Display the frame with detections
    cv2.imshow('Object Detection with Distance', cv2.resize(frame, (1920, 1080)))

    # Break the loop if 'q' is pressed
    if cv2.waitKey(10) & 0xFF == ord('q'):
        break

# Release the video capture object and close windows
cap.release()
cv2.destroyAllWindows()
