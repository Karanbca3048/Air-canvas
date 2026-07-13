# 🎨 AirCanvas – Draw in the Air Using Hand Gestures

## 📌 Overview

AirCanvas is a Computer Vision project that allows users to draw on a virtual canvas using only hand gestures captured through a webcam. Instead of using a mouse or touchscreen, the application tracks the user's hand in real time and converts finger movements into digital drawings.

This project demonstrates the power of Artificial Intelligence and Computer Vision by combining real-time hand tracking with gesture recognition to create a touch-free drawing experience.

---

## 🚀 Features

* ✋ Real-time hand tracking using a webcam
* 🖊️ Draw by moving your index finger in the air
* 🎨 Multiple color selection
* 🧽 Eraser mode to remove drawings
* ⚡ Smooth and responsive drawing experience
* 📷 No external hardware required
* 💻 Easy to run on any computer with a webcam

---

## 🛠️ Technologies Used

* Python
* OpenCV
* MediaPipe
* NumPy

---

## 📂 Project Structure

```
AirCanvas/
│
├── app.py                  # Main application
├── hand_tracking.py        # Hand tracking module
├── requirements.txt
├── README.md
└── assets/
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/your-username/AirCanvas.git
cd AirCanvas
```

### Create a virtual environment (Optional)

```bash
python -m venv venv
```

### Activate the environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

```bash
python app.py
```

After launching the application, your webcam will open automatically.

---

## 🖐️ How It Works

1. The webcam captures live video.
2. MediaPipe detects and tracks hand landmarks.
3. The application identifies the position of the index finger.
4. Finger movements are mapped onto a virtual canvas.
5. The drawn strokes are displayed in real time.
6. Users can switch colors or erase drawings using gesture-based controls.

---

## 💡 Applications

* Virtual whiteboards
* Online teaching
* Digital sketching
* Touchless user interfaces
* Interactive presentations
* Computer Vision learning projects

---

## 🔮 Future Improvements

* Save drawings as image files
* Undo and redo functionality
* Adjustable brush thickness
* Gesture shortcuts
* Shape recognition
* AI-powered handwriting recognition
* Multi-hand support

---

## 📸 Demo

Add screenshots or a GIF of your project here.

Example:

```
images/demo.gif
```

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome. Feel free to fork the repository, create a new branch, and submit a pull request.

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Karan Gidwani**

If you found this project helpful, consider giving it a ⭐ on GitHub.
