# core/voice_control.py
import speech_recognition as sr
import pyttsx3
import time

class VoiceControl:
    def __init__(self):
        self.engine = None
        self.recognizer = sr.Recognizer()
        self.init_engine()
        
    def init_engine(self):
        """Initialize voice engine"""
        try:
            self.engine = pyttsx3.init()
            voices = self.engine.getProperty('voices')
            for voice in voices:
                if "zira" in voice.name.lower():
                    self.engine.setProperty('voice', voice.id)
                    break
            self.engine.setProperty('rate', 170)
            self.engine.setProperty('volume', 0.95)
            print("✅ Voice engine initialized")
        except Exception as e:
            print(f"⚠️ Voice engine error: {e}")
    
    def speak(self, text):
        """Speak text"""
        try:
            print(f"\n🔊 JARVIS: {text}")
            if self.engine:
                self.engine.say(text)
                self.engine.runAndWait()
            else:
                print(f"⚠️ No voice: {text}")
        except Exception as e:
            print(f"❌ Speak error: {e}")
    
    def listen(self):
        """Listen for command"""
        try:
            mic = sr.Microphone(device_index=2)
            
            with mic as source:
                print("\n🎤 Listening...", end="", flush=True)
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                self.recognizer.energy_threshold = 3000
                
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=6)
                print(" 🔍", end="")
                
                command = self.recognizer.recognize_google(audio, language="en-IN")
                print(f"\n🎤 You: {command}")
                return command.lower()
                
        except sr.WaitTimeoutError:
            print(" ⏱️ No speech", end="")
            return None
        except sr.UnknownValueError:
            print(" ❌ Could not understand", end="")
            return None
        except Exception as e:
            print(f" ⚠️ Error: {e}", end="")
            return None

voice = VoiceControl()
speak = voice.speak
listen = voice.listen