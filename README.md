# Construction Safety AI

An AI-powered construction safety monitoring prototype that uses YOLO object detection to identify Personal Protective Equipment (PPE) compliance on construction sites.

## Overview

This project demonstrates how computer vision can be used to improve construction safety by automatically detecting:

- Hardhats
- Safety Vests
- Missing Hardhats
- Missing Safety Vests
- Workers on site

The model is trained using the Ultralytics Construction PPE Dataset and can analyze images to identify safety violations.

## Project Goals

- Demonstrate the use of AI in construction safety
- Detect PPE compliance using computer vision
- Identify workers not wearing required safety equipment
- Generate safety metrics and violation counts
- Provide a foundation for future real-time monitoring solutions

## Technologies

- Python
- YOLOv8 (Ultralytics)
- PyTorch
- OpenCV
- (future dashboard)

## Dataset

This project uses the Ultralytics Construction PPE Dataset:

https://docs.ultralytics.com/datasets/detect/construction-ppe/

### Dataset Classes

| Class ID | Class Name |
|-----------|------------|
| 0 | Hardhat |
| 1 | Mask |
| 2 | NO-Hardhat |
| 3 | NO-Mask |
| 4 | NO-Safety Vest |
| 5 | Person |
| 6 | Safety Cone |
| 7 | Safety Vest |
| 8 | Machinery |
| 9 | Vehicle |

## Project Structure

```text
ConstructionSafetyAI/
│
├── dataset/
│
├── runs/
│   └── detect/
│       └── train/
│           └── weights/
│               ├── best.pt
│               └── last.pt
│
├── train.py
├── detect.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### Clone the Repository

```bash
git clone https://github.com/nbisek/cv8105_project.git
cd ConstructionSafetyAI
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Training the Model

To train, run:

```bash
python train.py
```

After training completes, the model weights will be saved as:

```text
runs/detect/train/weights/best.pt
```

## Running Detection

Run:

```bash
python detect.py
```

Detection results will be saved under:

```text
runs/detect/predict/
```

## Safety Violation Detection

The prototype identifies PPE violations by detecting:

- NO-Hardhat
- NO-Safety Vest

Example output:

```text
Workers Detected: 12
Hardhat Violations: 2
Vest Violations: 1
Compliance Rate: 75%
```

## Future Enhancements

- Real-time webcam monitoring
- Live video analysis
- Streamlit dashboard
- Safety compliance reporting
- Email/SMS alerts
- Historical violation tracking
- Site-level safety analytics

## Disclaimer

This project is a proof-of-concept prototype intended for CV8105 course.

## Author

Negin Karbasi
