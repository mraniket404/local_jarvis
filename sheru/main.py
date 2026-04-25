import speech_recognition as sr
import pyttsx3
import webbrowser
import pyautogui
import datetime
import random
import os
import psutil
import threading
import queue
import time

# ============ VOICE SETUP ============
engine = pyttsx3.init()
voices = engine.getProperty('voices')
for voice in voices:
    if "zira" in voice.name.lower():
        engine.setProperty('voice', voice.id)
        break
engine.setProperty('rate', 170)
engine.setProperty('volume', 0.95)

speech_queue = queue.Queue()

def speak_worker():
    while True:
        try:
            text = speech_queue.get()
            if text:
                print(f"\n🔊 JARVIS: {text}")
                engine.say(text)
                engine.runAndWait()
        except:
            pass

threading.Thread(target=speak_worker, daemon=True).start()

def speak(text):
    speech_queue.put(text)

def listen():
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("\n🎤 Listening...", end="", flush=True)
            recognizer.adjust_for_ambient_noise(source, duration=0.3)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=6)
            command = recognizer.recognize_google(audio)
            print(f"\r🎤 You: {command}")
            return command.lower()
    except:
        return None

# ============ COMMANDS ============
def process(command):
    if not command:
        return None
    
    cmd = command.lower()
    
    # Exit
    if any(w in cmd for w in ["bye", "goodbye", "exit", "quit"]):
        return "EXIT"
    
    # Greetings
    if any(w in cmd for w in ["hello", "hi", "namaste"]):
        return random.choice(["Hello Sir!", "Namaste Sir!", "Hey Sir!"])

    if "how are you" in cmd or "kaise ho" in cmd:
        return random.choice(["I'm good Sir!", "Main theek hoon Sir!"])

    if "your name" in cmd or "what is your name" in cmd:
        return "I am JARVIS, your personal assistant!"

    # Time
    if any(w in cmd for w in ["time", "kitna baja"]):
        return f"Time is {datetime.datetime.now().strftime('%I:%M %p')} Sir!"

    # Date
    if "date" in cmd:
        return f"Today is {datetime.datetime.now().strftime('%B %d, %Y')} Sir!"

    # Day
    if "day" in cmd:
        return f"Today is {datetime.datetime.now().strftime('%A')} Sir!"

    # YouTube
    if "youtube" in cmd:
        if "search" in cmd:
            query = cmd.replace("youtube", "").replace("search", "").replace("on", "").replace("pe", "").strip()
            if query:
                webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
                return f"Searching YouTube for {query} Sir!"
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube Sir!"

    # Google
    if "google" in cmd:
        webbrowser.open("https://www.google.com")
        return "Opening Google Sir!"

    # Search
    if "search" in cmd:
        query = cmd.replace("search", "").strip()
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return f"Searching for {query} Sir!"

    # Open website
    if "open" in cmd:
        site = cmd.replace("open", "").strip()
        if "." in site:
            webbrowser.open(f"https://{site}")
            return f"Opening {site} Sir!"

    # Notepad
    if "notepad" in cmd:
        os.system("start notepad")
        return "Opening Notepad Sir!"

    # Calculator
    if "calculator" in cmd or "calc" in cmd:
        os.system("start calc")
        return "Opening Calculator Sir!"

    # Desktop
    if "desktop" in cmd:
        os.startfile(os.path.expanduser("~/Desktop"))
        return "Opening Desktop Sir!"

    # Downloads
    if "downloads" in cmd:
        os.startfile(os.path.expanduser("~/Downloads"))
        return "Opening Downloads Sir!"

    # Volume
    if "volume up" in cmd or "sound up" in cmd:
        pyautogui.press('volumeup')
        pyautogui.press('volumeup')
        pyautogui.press('volumeup')
        return "Volume increased Sir!"

    if "volume down" in cmd or "sound down" in cmd:
        pyautogui.press('volumedown')
        pyautogui.press('volumedown')
        pyautogui.press('volumedown')
        return "Volume decreased Sir!"

    if "mute" in cmd:
        pyautogui.press('volumemute')
        return "Muted Sir!"

    # Screenshot
    if "screenshot" in cmd:
        img = pyautogui.screenshot()
        img.save(f"screenshot_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png")
        return "Screenshot taken Sir!"

    # Battery
    if "battery" in cmd:
        battery = psutil.sensors_battery()
        if battery:
            return f"Battery is at {battery.percent} percent Sir!"

    # Joke
    if "joke" in cmd:
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "What do you call a fake noodle? An impasta!",
            "Why did the scarecrow win an award? He was outstanding in his field!"
        ]
        return random.choice(jokes)

    # Song
    if "play" in cmd or "song" in cmd or "gaana" in cmd:
        song = cmd.replace("play", "").replace("song", "").replace("gaana", "").strip()
        webbrowser.open(f"https://www.youtube.com/results?search_query={song}")
        return f"Playing {song} on YouTube Sir!"

    # Weather
    if "weather" in cmd:
        return "Please tell me your city name Sir!"

    # Wikipedia
    if "wikipedia" in cmd or "wiki" in cmd:
        query = cmd.replace("wikipedia", "").replace("wiki", "").strip()
        webbrowser.open(f"https://en.wikipedia.org/wiki/{query.replace(' ', '_')}")
        return f"Opening Wikipedia page for {query} Sir!"

    # Lock
    if "lock" in cmd:
        pyautogui.hotkey('win', 'l')
        return "Screen locked Sir!"

    # Shutdown
    if "shutdown" in cmd:
        return "Are you sure you want to shutdown? Say yes to confirm"
    
    if "yes" in cmd and "shutdown" in locals():
        os.system("shutdown /s /t 5")
        return "Shutting down in 5 seconds Sir!"

    # Restart
    if "restart" in cmd:
        os.system("shutdown /r /t 5")
        return "Restarting in 5 seconds Sir!"

    # Sleep
    if "sleep" in cmd:
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
        return "Going to sleep Sir!"

    # Default
    responses = [
        "Yes Sir, I'm listening!",
        "How can I help you Sir?",
        "What would you like me to do?",
        "Command please Sir!"
    ]
    return random.choice(responses)

# ============ MAIN ============
def main():
    os.system('cls')
    print("="*60)
    print("        J.A.R.V.I.S - Your Personal Assistant")
    print("="*60)
    print("\n🎤 I'm listening... Say something!")
    print("\n💡 Try these commands:")
    print("   • Hello / How are you")
    print("   • Open YouTube / Google")
    print("   • Search [something]")
    print("   • Open Notepad / Calculator / Desktop")
    print("   • Volume up / down / mute")
    print("   • Time / Date / Day")
    print("   • Take screenshot")
    print("   • Battery status")
    print("   • Tell me a joke")
    print("   • Play [song name]")
    print("   • Wikipedia [topic]")
    print("   • Lock screen")
    print("   • Goodbye")
    print("\n" + "="*60)
    
    speak("JARVIS is ready Sir!")
    
    while True:
        try:
            command = listen()
            
            if command:
                print(f"\n📝 Command: {command}")
                response = process(command)
                
                if response == "EXIT":
                    speak("Goodbye Sir! Have a great day!")
                    break
                
                if response:
                    speak(response)
                    
        except KeyboardInterrupt:
            speak("Goodbye Sir!")
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()