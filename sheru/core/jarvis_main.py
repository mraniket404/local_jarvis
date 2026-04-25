# core/jarvis_main.py
import webbrowser
import pyautogui
import datetime
import random
import os
import psutil
import subprocess
import time

class Jarvis:
    def __init__(self):
        self.name = "JARVIS"
        self.user_name = None
        
    def process(self, command):
        if not command:
            return "Sir, boliye!"
        
        command = command.lower().strip()
        print(f"📝 Command: {command}")
        
        # ============ EXIT ============
        if any(word in command for word in ["bye", "goodbye", "exit", "quit", "band ho", "so jao"]):
            return "EXIT"
        
        # ============ GREETINGS ============
        if any(word in command for word in ["hello", "hi", "namaste", "hey", "hola"]):
            return random.choice(["Hello Sir! JARVIS here! 😊", "Namaste Sir! Kya karna hai? 🎯", "Hey Sir! Main sun raha hoon! 💪"])
        
        if "kaise ho" in command:
            return "Main theek hoon Sir! Aap sunao? 😎"
        
        # ============ YOUTUBE ============
        if "youtube" in command or "yt" in command:
            # Open YouTube
            if any(word in command for word in ["open", "khol", "chala", "dekhna"]):
                webbrowser.open("https://www.youtube.com")
                return "YouTube khol diya Sir! 🎬"
            
            # Search on YouTube
            if any(word in command for word in ["search", "dhund", "dekh"]):
                # Extract search query
                query = command
                for word in ["youtube", "yt", "pe", "search", "dhund", "dekh", "video", "song", "gaana"]:
                    query = query.replace(word, "")
                query = query.strip()
                if query:
                    webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
                    return f"YouTube pe '{query}' search kar raha hoon Sir! 🔍"
            
            # Play on YouTube
            if any(word in command for word in ["play", "chala", "baja"]):
                query = command.replace("play", "").replace("chala", "").replace("baja", "").strip()
                if query:
                    webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
                    return f"'{query}' play kar raha hoon Sir! 🎵"
            
            webbrowser.open("https://www.youtube.com")
            return "YouTube khol diya Sir! 🎬"
        
        # ============ GOOGLE ============
        if "google" in command:
            if any(word in command for word in ["open", "khol", "chala"]):
                webbrowser.open("https://www.google.com")
                return "Google khol diya Sir! 🔍"
            
            if any(word in command for word in ["search", "dhund"]):
                query = command.replace("google", "").replace("search", "").replace("dhund", "").replace("pe", "").strip()
                if query:
                    webbrowser.open(f"https://www.google.com/search?q={query}")
                    return f"Google pe '{query}' search kar raha hoon Sir! 🌐"
            
            webbrowser.open("https://www.google.com")
            return "Google khol diya Sir! 🔍"
        
        # ============ GENERAL SEARCH ============
        if command.startswith("search "):
            query = command.replace("search ", "").strip()
            webbrowser.open(f"https://www.google.com/search?q={query}")
            return f"'{query}' search kar raha hoon Sir! 🔍"
        
        # ============ FOLDERS ============
        if any(word in command for word in ["desktop", "desktop khol", "desktop open", "home screen"]):
            os.startfile(os.path.expanduser("~/Desktop"))
            return "Desktop khol diya Sir! 📁"
        
        if any(word in command for word in ["downloads", "download khol", "download open"]):
            os.startfile(os.path.expanduser("~/Downloads"))
            return "Downloads khol diya Sir! 📂"
        
        if any(word in command for word in ["documents", "document khol", "my documents"]):
            os.startfile(os.path.expanduser("~/Documents"))
            return "Documents khol diya Sir! 📄"
        
        # ============ VOLUME ============
        if any(word in command for word in ["volume up", "awaz badhao", "tez karo", "zorr se"]):
            for _ in range(3):
                pyautogui.press('volumeup')
            return "Volume badha diya Sir! 🔊"
        
        if any(word in command for word in ["volume down", "awaz kam", "dheere karo", "soft karo"]):
            for _ in range(3):
                pyautogui.press('volumedown')
            return "Volume kam kar diya Sir! 🔉"
        
        if any(word in command for word in ["mute", "awaz band", "chup karo"]):
            pyautogui.press('volumemute')
            return "Mute kar diya Sir! 🔇"
        
        # ============ APPS ============
        # Notepad
        if any(word in command for word in ["notepad", "note pad", "notepad open", "open notepad", "notepad khol", "khol notepad"]):
            os.system("start notepad")
            return "Notepad khol diya Sir! 📝"
        
        # Calculator
        if any(word in command for word in ["calculator", "calc", "calculator open", "open calculator", "calculator khol"]):
            os.system("start calc")
            return "Calculator khol diya Sir! 🧮"
        
        # Chrome
        if any(word in command for word in ["chrome", "google chrome", "browser"]):
            webbrowser.open("https://www.google.com")
            return "Chrome khol diya Sir! 🌐"
        
        # VS Code
        if any(word in command for word in ["vscode", "vs code", "code editor"]):
            os.system("start code")
            return "VS Code khol diya Sir! 💻"
        
        # Paint
        if "paint" in command:
            os.system("start mspaint")
            return "Paint khol diya Sir! 🎨"
        
        # ============ TIME & DATE ============
        if any(word in command for word in ["time", "baja", "kitna baja", "current time"]):
            now = datetime.datetime.now()
            return f"Sir, time hai {now.strftime('%I:%M %p')} ⏰"
        
        if any(word in command for word in ["date", "tarikh", "aaj ka din"]):
            now = datetime.datetime.now()
            return f"Sir, aaj {now.strftime('%B %d, %Y')} hai 📅"
        
        if "day" in command or "kaunsa din" in command:
            now = datetime.datetime.now()
            return f"Sir, aaj {now.strftime('%A')} hai 📆"
        
        # ============ SCREENSHOT ============
        if any(word in command for word in ["screenshot", "screen shot", "photo le", "snapshot"]):
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            img = pyautogui.screenshot()
            img.save(f"screenshot_{timestamp}.png")
            return f"Screenshot le liya Sir! Screenshot_{timestamp}.png 📸"
        
        # ============ BATTERY ============
        if any(word in command for word in ["battery", "battery kitna", "power left", "charge"]):
            try:
                battery = psutil.sensors_battery()
                if battery:
                    percent = battery.percent
                    plugged = "charging" if battery.power_plugged else "discharging"
                    return f"Sir, battery {percent}% hai aur {plugged} hai! 🔋"
            except:
                return "Sir, battery info nahi le pa raha! 🔋"
        
        # ============ CPU & RAM ============
        if any(word in command for word in ["cpu", "processor", "system load"]):
            cpu_percent = psutil.cpu_percent()
            return f"Sir, CPU usage {cpu_percent}% hai! 💻"
        
        if any(word in command for word in ["ram", "memory", "storage", "memory usage"]):
            memory = psutil.virtual_memory()
            return f"Sir, RAM {memory.percent}% used hai! Total {memory.total/1e9:.1f}GB mein se {memory.used/1e9:.1f}GB used 🧠"
        
        # ============ JOKE ============
        if any(word in command for word in ["joke", "hasao", "funny", "mazak", "comedy"]):
            jokes = [
                "Why don't scientists trust atoms? Because they make up everything! 😂",
                "What do you call a fake noodle? An impasta! 🍝",
                "Why did the scarecrow win an award? He was outstanding in his field! 🌾",
                "What do you call a bear with no teeth? A gummy bear! 🐻",
                "Why don't eggs tell jokes? They'd crack each other up! 🥚"
            ]
            return random.choice(jokes)
        
        # ============ QUOTE ============
        if any(word in command for word in ["quote", "inspiration", "motivation", "good thought"]):
            quotes = [
                "Karm kar, fal ki chinta mat kar! - Geeta 📖",
                "The only limit is your mind! 💪",
                "Success is not final, failure is not fatal. 🎯",
                "Be the change you wish to see! 🌟",
                "Believe you can and you're halfway there! 🚀"
            ]
            return random.choice(quotes)
        
        # ============ PLAY SONG ============
        if any(word in command for word in ["play song", "gaana chala", "song play", "music play", "baja"]):
            # Extract song name
            song = command
            for word in ["play", "song", "gaana", "chala", "baja", "music"]:
                song = song.replace(word, "")
            song = song.strip()
            
            if song:
                webbrowser.open(f"https://www.youtube.com/results?search_query={song} songs")
                return f"'{song}' play kar raha hoon YouTube pe! 🎵"
            else:
                webbrowser.open("https://www.youtube.com")
                return "YouTube khol diya Sir! Kaunsa gaana chalao? 🎵"
        
        # ============ NAME MEMORY ============
        if "mera naam" in command and "hai" in command and "kya" not in command:
            name = command.replace("mera naam", "").replace("hai", "").replace("hain", "").strip()
            if name:
                self.user_name = name
                return f"Achha Sir! Main aapko {name} bulunga! Kaise help karu? 😊"
        
        if any(word in command for word in ["mera naam kya hai", "my name", "what is my name"]):
            if self.user_name:
                return f"Sir, aapka naam {self.user_name} hai!"
            return "Sir, aapne apna naam nahi bataya! Pehle boliye 'mera naam X hai'"
        
        # ============ WEBSITES ============
        websites = {
            "github": "github.com", "gmail": "gmail.com", "facebook": "facebook.com",
            "instagram": "instagram.com", "twitter": "twitter.com", "linkedin": "linkedin.com",
            "amazon": "amazon.in", "flipkart": "flipkart.com", "netflix": "netflix.com",
            "hotstar": "hotstar.com", "chatgpt": "chat.openai.com", "whatsapp": "web.whatsapp.com"
        }
        
        for site, url in websites.items():
            if site in command and any(word in command for word in ["open", "khol", "chala"]):
                webbrowser.open(f"https://{url}")
                return f"{site.title()} khol diya Sir! 🌐"
        
        # ============ SHUTDOWN / RESTART ============
        if "shutdown" in command or "band kar" in command:
            return "Sir, shutdown confirm? 'Yes' ya 'No' boliye!"
        
        # ============ DEFAULT RESPONSE ============
        default_responses = [
            f"Sir, '{command}' samajh gaya! Kuch aur? 🎯",
            "Haan Sir! Main sun raha hoon! 💪",
            "Boliye Sir! Kya karna hai? 😊",
            "Sir, main yahan hoon! Command do! 🚀"
        ]
        return random.choice(default_responses)