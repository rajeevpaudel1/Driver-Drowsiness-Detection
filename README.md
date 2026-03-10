# 🚗 Driver Drowsiness Detection System

A **Computer Vision project built with Python, OpenCV, and MediaPipe** that detects signs of driver fatigue in real time using facial landmarks.

The system monitors **eye closure and yawning behavior** through a webcam feed and triggers an **alarm alert** when the driver appears to be drowsy.

This project was built as a **learning and fun experiment** to explore how computer vision can be applied to driver safety systems.

---

# 📸 How It Works

The system uses **MediaPipe Face Mesh** to detect facial landmarks from a live camera feed.

Using these landmarks, the program calculates:

* **Eye Aspect Ratio (EAR)** → detects prolonged eye closure
* **Mouth Aspect Ratio (MAR)** → detects yawning
* **Fatigue Score** → accumulates fatigue signals over time

When the fatigue score crosses a certain threshold, the system triggers an **alarm sound** to wake the driver.

---

# ✨ Features

* Real-time **face mesh detection**
* Eye closure detection using **EAR**
* Yawning detection using **MAR**
* **Fatigue scoring system**
* Real-time **driver status display**
* **Alarm alert system**
* Simple and lightweight implementation

Driver status shown in the system:

* `AWAKE`
* `YAWNING`
* `DROWSY`
* `SLEEP ALERT`

---

# 🛠 Technologies Used

* Python
* OpenCV
* MediaPipe
* NumPy
* SciPy
* Playsound

---

# 📂 Project Structure

```
Driver-Drowsiness-Detection/
│
├── drowsiness_detection.py
├── alarm.wav
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

Clone the repository:

```
git clone https://github.com/yourusername/Driver-Drowsiness-Detection.git
cd Driver-Drowsiness-Detection
```

Install dependencies:

```
pip install -r requirements.txt
```

Or install manually:

```
pip install opencv-python mediapipe numpy scipy playsound==1.2.2
```

---

# ▶️ Running the Project

Run the script:

```
python drowsiness_detection.py
```

The webcam will open and start monitoring the driver's face.

Press **ESC** to exit.

---

# 🔔 Fun Detail

For testing the alarm system, the alert sound used in this project is **a voice clip of KP Oli** instead of a normal alarm tone 😅.

This was purely done as a **fun experiment while learning computer vision** — no offense intended.

---

# 📌 Future Improvements

Possible upgrades for this project:

* Head pose detection (driver looking away)
* Blink rate detection (PERCLOS method)
* Fatigue visualization dashboard
* Deep learning based fatigue classification
* Mobile or embedded deployment

---

# 📜 License

This project is open-source and available under the **MIT License**.

---

# 🙌 Acknowledgment

This project was built as a **learning exercise to explore real-time computer vision and driver monitoring systems**.

If you found this project interesting, feel free to ⭐ the repository.
