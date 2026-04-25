import os
import pyautogui

def open_chrome():
    os.system("start chrome")

def open_vscode():
    os.system("code")

def open_folder(path):
    os.startfile(path)

def shutdown():
    os.system("shutdown /s /t 5")

def restart():
    os.system("shutdown /r /t 5")

def screenshot():
    img = pyautogui.screenshot()
    img.save("screenshot.png")
    return "Screenshot saved"

def volume_up():
    pyautogui.press("volumeup")

def volume_down():
    pyautogui.press("volumedown")