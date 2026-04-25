# core/human_voice.py
import pyttsx3
import random
import time
import threading
from gtts import gTTS
import os
import pygame

class HumanVoice:
    def __init__(self):
        # Pyttsx3 for offline voice
        self.engine = pyttsx3.init()
        self.setup_voice()
        
        # Voice emotions
        self.emotions = {
            "happy": ["😊", "🎉", "😄"],
            "sad": ["😔", "😢", "🥺"],
            "excited": ["🤩", "🔥", "⚡"],
            "confused": ["🤔", "😕", "🧐"],
            "laughing": ["😂", "🤣", "😆"],
            "wink": ["😉", "👀", "✨"]
        }
        
        # Natural fillers (human-like)
        self.fillers = ["hmm", "aah", "achha", "theek hai", "samajh gaya"]
        
    def setup_voice(self):
        """Setup natural voice properties"""
        voices = self.engine.getProperty('voices')
        
        # Select best voice (try different indices)
        for voice in voices:
            if "zira" in voice.name.lower() or "female" in voice.name.lower():
                self.engine.setProperty('voice', voice.id)
                break
        
        # Natural speed (not too fast, not too slow)
        self.engine.setProperty('rate', 160)
        self.engine.setProperty('volume', 0.95)
    
    def speak(self, text, emotion="normal"):
        """Speak with emotion and natural pauses"""
        
        # Add emotion emoji
        if emotion in self.emotions:
            emoji = random.choice(self.emotions[emotion])
            text = f"{text} {emoji}"
        
        # Add natural pauses
        text = self.add_natural_pauses(text)
        
        print(f"🤖 Sheru ({emotion}): {text}")
        
        # Speak in thread (non-blocking)
        thread = threading.Thread(target=self._speak_thread, args=(text,))
        thread.start()
    
    def _speak_thread(self, text):
        """Internal speak method"""
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except:
            pass
    
    def add_natural_pauses(self, text):
        """Add natural pauses like human"""
        # Replace commas and periods with slight pauses
        text = text.replace(".", ".  ")
        text = text.replace("!", "!  ")
        text = text.replace("?", "?  ")
        return text
    
    def think(self):
        """Thinking sound effect"""
        thinker = random.choice(["hmm...", "achha...", "dekhte hain...", "socho..."])
        print(f"🤔 Sheru: {thinker}")
        self.engine.say(thinker)
        self.engine.runAndWait()

# Global instance
voice = HumanVoice()

def speak(text, emotion="normal"):
    """Main speak function with emotion"""
    voice.speak(text, emotion)

def think():
    """Thinking effect"""
    voice.think()