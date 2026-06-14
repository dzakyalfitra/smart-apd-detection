# Smart APD Detection — YOLO + Arduino

Real-time **APD (Alat Pelindung Diri)** compliance detection using a custom-trained YOLOv8 model with Arduino-based visual/audio feedback.

## How It Works

1. **Webcam** captures live video feed
2. **YOLOv8m** (custom-trained) detects two classes:
   - `Coverall` → worker is properly wearing protective gear
   - `Without_Coverall` → worker is not compliant
3. **Python** sends serial commands to Arduino:
   - `'1'` → APD complete (Green LED on)
   - `'2'` → APD incomplete (Red LED + Buzzer blink)
   - `'0'` → No detection (all off, with 5s blink timeout)

## Project Files

| File | Description |
|------|-------------|
| `od.py` | Main inference script — webcam + YOLO + serial to Arduino |
| `import cv2.py` | Variant with distance estimation (monocular) |
| `OD.ipynb` | Jupyter notebook with YOLOv8 training (100 epochs) |
| `best.pt` | Trained model weights (final mAP50: 0.946) |
| `sketch_nov11a.ino` | Arduino firmware — LED/buzzer control |
| `PSTE_...laporan.pdf` | Project report (Bahasa Indonesia) |
| `requirements.txt` | Python dependencies |

## Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Upload Arduino sketch (sketch_nov11a.ino) to Arduino board

# 3. Update COM port in od.py to match your Arduino connection
#    arduino = serial.Serial('COM8', 9600, timeout=1)  # change COM8 as needed

# 4. Run detection
python od.py
#    Press 'q' to quit
```

## Hardware

- Arduino Uno (or compatible) with Green LED (pin 2), Red LED (pin 3), Buzzer (pin 4)
- Webcam connected to PC

## Model Performance

| Metric | Value |
|--------|-------|
| mAP50 | 0.946 |
| Precision | 0.910 |
| Recall | 0.907 |
| Epochs | 100 |
| Training time | ~1.55 hours (RTX 4070 Ti) |

## Team — PSTE Kelompok 1

Universitas Syiah Kuala — Sistem Kendali Cerdas
