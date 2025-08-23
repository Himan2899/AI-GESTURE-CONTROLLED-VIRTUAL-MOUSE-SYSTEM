🖱 AI Virtual Mouse + Gesture Control System

An advanced AI-powered virtual mouse system that uses hand gestures to control your computer.
Built with OpenCV, Mediapipe, and PyAutoGUI, this project introduces AI Mode Thinking, where different modes activate unique features, ensuring no gesture clashes.

🚀 Features
🔹 Base Functionalities

Mouse Control Mode → Move cursor with index finger, click with finger taps.

Drawing Mode → Draw on a canvas with fingertip.

Scroll Mode → Scroll up/down using vertical hand movement.

Right Click Mode → Perform right-click gesture.

Drag & Drop Mode → Grab items and drop them via gestures.

Virtual Keyboard Mode → On-screen keyboard typing with gestures.

App Switcher Mode → Switch between applications (Alt+Tab style).

🔹 AI Mode Thinking

Unique mode-switch gestures (no overlap).

Each mode has its own gesture set.

Prevents confusion from similar gestures.

Acts like an AI brain switching context between tasks.

🔹 Extra Enhancements

🧹 Canvas Clear Gesture (wiping hand clears the drawing).

🎨 Color Changer (switch pen colors with a gesture).

📁 Save Drawing to file.

🔔 On-screen Notifications for mode change.

🎤 Voice Feedback for actions (“Canvas Cleared”).


## 🎮 Gesture Map  

### 🖱 Mouse Mode  
- **Activation Gesture:** ✋🏻 Open Palm  
- **Gestures:**  
  - 👉🏻 Index Finger → Move Cursor  
  - ✌🏻 Index + Middle → Left Click  

---

### ✏️ Drawing Mode  
- **Activation Gesture:** 👍🏻 Thumbs Up  
- **Gestures:**  
  - 👉🏻 Index Finger → Draw  
  - ✌🏻 V Sign → Change Color  
  - 🖐🏻 Wipe Motion → Clear Canvas  

---

### 📜 Scroll Mode  
- **Activation Gesture:** ✌🏻 Peace Sign  
- **Gestures:**  
  - 🤚🏻 Hand Up → Scroll Up  
  - 🤚🏻 Hand Down → Scroll Down  

---

### 🖱 Right Click Mode  
- **Activation Gesture:** 👊🏻 Closed Fist  
- **Gestures:**  
  - 👍🏻 Thumb Out → Right Click  

---

### 📂 Drag & Drop Mode  
- **Activation Gesture:** 🤞🏻 Pinch Gesture  
- **Gestures:**  
  - ✊🏻 Pinch + Move → Drag  
  - ✋🏻 Release → Drop  

---

### ⌨️ Virtual Keyboard  
- **Activation Gesture:** 🖖🏻 Vulcan Salute  
- **Gestures:**  
  - 👉🏻 Point to Key → Press  

---

### 🔄 App Switcher  
- **Activation Gesture:** 🤟🏻 Rock Gesture  
- **Gestures:**  
  - 👋🏻 Swipe Left → Switch App Left  
  - 👋🏻 Swipe Right → Switch App Right



🛠 Installation
1. Clone the Repository
git clone https://github.com/your-username/ai-virtual-mouse.git
cd ai-virtual-mouse

2. Install Dependencies
pip install -r requirements.txt

3. Run the Application
python main.py

📦 Requirements

Python 3.8+

OpenCV

Mediapipe

PyAutoGUI

Pyttsx3 (for voice feedback)

Numpy

Install all with:

pip install opencv-python mediapipe pyautogui pyttsx3 numpy

📸 How It Works

Webcam detects your hand landmarks using Mediapipe.

AI Mode Thinking checks which mode gesture you perform.

Switches into that mode (e.g., Drawing, Scrolling).

Executes sub-gestures specific to the mode.

Shows notifications + voice feedback for clarity.

📁 Project Structure
AI-Virtual-Mouse/
│── main.py              # Main application
│── requirements.txt     # Dependencies
│── README.md            # Documentation
│── drawings/            # Saved drawing files

🌟 Future Enhancements

🤚🏻 Multi-hand support (two-hand gestures).

🎙 Voice + Gesture hybrid commands.

🖥 Cross-platform support (Windows, Mac, Linux).

🧠 ML-powered gesture customization.

🏆 Acknowledgements

** Mediapipe

** OpenCV

** PyAutoGUI

## Support
If you find this project helpful, please give it a ⭐️ on GitHub!

📞 Contact
For any queries or support, please reach out to us through:

Email: himanshuofficialuserid@gmail.com
Developed with ❤️ by Himanshu Bali 💻👨‍💻🚀
