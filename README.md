# AI-Based Online Exam Fraud Detection Using OpenCV

## Project Overview

This project is a Computer Vision application developed using Python and OpenCV to monitor students during online examinations through a webcam.

The system helps detect potential cheating behavior in real time by analyzing the participant's face captured from the webcam.

---

## Features

### Face Detection

Detects and tracks faces using OpenCV Haar Cascade Classifier.

### Multiple Face Detection

Generates a warning when more than one face appears in the camera frame.

### Missing Face Detection

Detects when the participant's face is not visible for more than 3 seconds.

### Screenshot Evidence

Automatically saves screenshots whenever suspicious activity is detected.

### Activity Logging

Records all suspicious events in a log file for later review.

---

## Technologies Used

* Python 3
* OpenCV
* NumPy
* Haar Cascade Classifier

---

## Project Structure

```text
Exam_Fraud_Detection/
│
├── main.py
├── requirements.txt
├── README.md
│
├── screenshots/
│
├── logs/
│   └── cheating_log.txt
```

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/Oumar2025/Exam_Fraud_Detection.git
cd Exam_Fraud_Detection
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

```bash
python main.py
```

Press **Q** Or **Ctrl+C** on the keyboard to close the application.

---

## How It Works

### Normal Condition

* One face is detected.
* The system continues monitoring.

### Multiple Faces

* More than one face appears.
* Warning message is displayed.
* Screenshot is saved.
* Event is recorded in the log file.

### Face Missing

* No face is detected for more than 3 seconds.
* Warning message is displayed.
* Screenshot is saved.
* Event is recorded in the log file.

---

## Sample Log Output

```text
[2026-06-09 14:08:53] Multiple faces detected
[2026-06-09 14:12:16] Face not visible for more than 3 seconds
```

---

## Educational Purpose

This project was developed as a practical exercise for learning:

* Computer Vision
* Object Detection
* Face Detection
* Real-Time Video Processing
* AI-Based Monitoring Systems

---

## Author

**Oumarou Fofana**

GitHub: https://github.com/Oumar2025
