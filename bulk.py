import cv2
import ctypes
import time
import win32gui
import win32con

# Load video
cap = cv2.VideoCapture("graphics.mp4")
fps = cap.get(cv2.CAP_PROP_FPS)
wait_time = int(1000 / fps)

# Create OpenCV window
cv2.namedWindow("Video", cv2.WND_PROP_FULLSCREEN)
cv2.setWindowProperty("Video", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

# Get the window handle
hwnd = win32gui.FindWindow(None, "Video")

# Make window click-through (so you can interact with desktop)
# WS_EX_LAYERED | WS_EX_TRANSPARENT
style = win32gui.GetWindowLong(hwnd, win32con.GWL_EXSTYLE)
win32gui.SetWindowLong(hwnd, win32con.GWL_EXSTYLE, style | win32con.WS_EX_LAYERED | win32con.WS_EX_TRANSPARENT)

# Optional: make window topmost (behind taskbar) if you want like wallpaper
win32gui.SetWindowPos(hwnd, win32con.HWND_BOTTOM, 0, 0, 0, 0,
                      win32con.SWP_NOMOVE | win32con.SWP_NOSIZE | win32con.SWP_NOACTIVATE)

# Play video
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)  # Loop video
        continue

    cv2.imshow("Video", frame)
    if cv2.waitKey(wait_time) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

