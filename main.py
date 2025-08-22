
import cv2
import numpy as np
import pyautogui
import time
import pyttsx3
import subprocess
from HandTrackingModule import HandDetector

# Camera and screen settings
wCam, hCam = 640, 480
frameR = 100
smoothening = 7
pTime = 0
plocX, plocY = 0, 0
clocX, clocY = 0, 0

# Drawing settings
drawCanvas = np.zeros((hCam, wCam, 3), np.uint8)
brushColor = (0, 0, 255)
colors = [(0, 0, 255), (0, 255, 0), (255, 0, 0), (0, 255, 255)]
colorIndex = 0

# Control flags
mode = "Mouse"
dragging = False
clearNotificationTime = 0
showClearText = False
scrollText = ""
scrollCooldown = time.time()
scrollFeedbackTime = 0
lastSwipeTime = time.time()
lastHandX = 0

# Voice feedback setup
engine = pyttsx3.init()
engine.setProperty('rate', 160)
engine.setProperty('volume', 1.0)
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Initialize webcam and detector
cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)
detector = HandDetector(max_num_hands=1)
wScr, hScr = pyautogui.size()

while True:
    success, img = cap.read()
    img = detector.findHands(img)
    lmList = detector.findPosition(img, draw=False)

    if lmList:
        x1, y1 = lmList[8][1:]
        x2, y2 = lmList[12][1:]
        x3, y3 = lmList[4][1:]

        fingers = [
            1 if lmList[8][2] < lmList[6][2] else 0,
            1 if lmList[12][2] < lmList[10][2] else 0,
            1 if lmList[4][1] < lmList[3][1] else 0,
            1 if lmList[16][2] < lmList[14][2] else 0,
            1 if lmList[20][2] < lmList[18][2] else 0,
        ]

        # --- Mode Switching ---
        if fingers == [1, 1, 0, 0, 0]:
            mode = "Mouse"
            speak("Mouse Mode")
            time.sleep(1)
        elif fingers == [1, 0, 0, 1, 1]:
            mode = "Draw"
            speak("Draw Mode")
            time.sleep(1)
        elif fingers == [1, 1, 0, 0, 1]:
            mode = "Scroll"
            speak("Scroll Mode")
            time.sleep(1)
        elif fingers == [1, 0, 1, 0, 1]:
            mode = "Utility"
            speak("Utility Mode")
            time.sleep(1)

        # --- Mouse Mode ---
        if mode == "Mouse":
            if fingers == [1, 0, 0, 0, 0]:
                x3 = np.interp(x1, (frameR, wCam - frameR), (0, wScr))
                y3 = np.interp(y1, (frameR, hCam - frameR), (0, hScr))
                clocX = plocX + (x3 - plocX) / smoothening
                clocY = plocY + (y3 - plocY) / smoothening
                pyautogui.moveTo(clocX, clocY)
                cv2.circle(img, (x1, y1), 15, (255, 0, 0), cv2.FILLED)
                plocX, plocY = clocX, clocY
            elif fingers == [1, 1, 0, 0, 0]:
                if np.hypot(x2 - x1, y2 - y1) < 40:
                    pyautogui.click()
                    speak("Click")
                    time.sleep(0.2)
            elif fingers == [1, 1, 1, 0, 0]:
                pyautogui.click(button='right')
                speak("Right Click")
                time.sleep(0.4)
            elif np.hypot(x1 - x3, y1 - y3) < 40 and not dragging:
                dragging = True
                pyautogui.mouseDown()
                speak("Drag Start")
            elif np.hypot(x1 - x3, y1 - y3) >= 40 and dragging:
                dragging = False
                pyautogui.mouseUp()
                speak("Drop")

        # --- Draw Mode ---
        elif mode == "Draw":
            if fingers == [1, 0, 0, 0, 0]:
                cv2.circle(img, (x1, y1), 10, brushColor, cv2.FILLED)
                if plocX == 0 and plocY == 0:
                    plocX, plocY = x1, y1
                cv2.line(drawCanvas, (plocX, plocY), (x1, y1), brushColor, 7)
                plocX, plocY = x1, y1
            elif fingers[:4] == [1, 1, 1, 1] and fingers[4] == 0:
                colorIndex = (colorIndex + 1) % len(colors)
                brushColor = colors[colorIndex]
                speak("Color changed")
                time.sleep(0.5)
            elif sum(fingers) == 5:
                drawCanvas = np.zeros((hCam, wCam, 3), np.uint8)
                showClearText = True
                clearNotificationTime = time.time()
                speak("Canvas cleared")
                time.sleep(0.5)
            dx = abs(x1 - lastHandX)
            if dx > 100 and (time.time() - lastSwipeTime) > 1:
                drawCanvas = np.zeros((hCam, wCam, 3), np.uint8)
                showClearText = True
                clearNotificationTime = time.time()
                speak("Canvas cleared")
                lastSwipeTime = time.time()
            lastHandX = x1
        else:
            plocX, plocY = 0, 0

        # --- Scroll Mode ---
        if mode == "Scroll":
            if fingers[:3] == [1, 1, 0]:
                scrollSpeed = y2 - y1
                if abs(scrollSpeed) > 20 and (time.time() - scrollCooldown) > 0.4:
                    pyautogui.scroll(300 if scrollSpeed < 0 else -300)
                    scrollText = "Scrolling Up" if scrollSpeed < 0 else "Scrolling Down"
                    speak(scrollText.lower())
                    scrollFeedbackTime = time.time()
                    scrollCooldown = time.time()

        # --- Utility Mode ---
        if mode == "Utility":
            if sum(fingers) == 5:
                speak("Opening virtual keyboard")
                subprocess.Popen("osk", shell=True)
                time.sleep(1)
            elif fingers == [1, 1, 0, 1, 0]:
                pyautogui.keyDown('alt')
                pyautogui.press('tab')
                pyautogui.keyUp('alt')
                speak("Switch App")
                time.sleep(1)

    # Overlay drawings
    imgGray = cv2.cvtColor(drawCanvas, cv2.COLOR_BGR2GRAY)
    _, imgInv = cv2.threshold(imgGray, 50, 255, cv2.THRESH_BINARY_INV)
    imgInv = cv2.cvtColor(imgInv, cv2.COLOR_GRAY2BGR)
    img = cv2.bitwise_and(img, imgInv)
    img = cv2.bitwise_or(img, drawCanvas)

    # FPS
    cTime = time.time()
    fps = 1 / (cTime - pTime)
    pTime = cTime
    cv2.putText(img, f'{mode} Mode - FPS: {int(fps)}', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

    # Notifications
    if showClearText and (time.time() - clearNotificationTime < 2):
        cv2.putText(img, "Canvas Cleared", (180, 450), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3)
    if scrollText and (time.time() - scrollFeedbackTime < 1.5):
        cv2.putText(img, scrollText, (200, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
    else:
        scrollText = ""

    # Show
    cv2.imshow("AI Virtual Mouse | AI Mode Thinking", img)

    key = cv2.waitKey(1)
    if key == ord('s'):
        filename = f"drawing_{int(time.time())}.png"
        cv2.imwrite(filename, drawCanvas)
    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()