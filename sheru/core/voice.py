# core/voice.py
import speech_recognition as sr
import pyttsx3
import time

engine = pyttsx3.init()
engine.setProperty('rate', 170)
engine.setProperty('volume', 0.9)

# Use the working microphone index
WORKING_MIC_INDEX = 2  # Your realme Buds T310

def speak(text):
    print("Sheru:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    
    # Optimized settings for your microphone
    r.energy_threshold = 3000
    r.dynamic_energy_threshold = True
    r.pause_threshold = 0.8
    
    try:
        # Use your working microphone
        mic = sr.Microphone(device_index=WORKING_MIC_INDEX)
        
        with mic as source:
            print("🎤 Adjusting for ambient noise...")
            r.adjust_for_ambient_noise(source, duration=1.5)
            print(f"🎤 Listening... (Energy threshold: {r.energy_threshold:.0f})")
            
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
            print("🔍 Processing...")
            
            command = r.recognize_google(audio, language="en-IN")
            command = command.lower().strip()
            
            if command:
                print("You:", command)
                return command
            else:
                print("⚠️ Empty command")
                return ""
                
    except sr.RequestError as e:
        print(f"❌ Google API error: {e}")
        speak("Internet connection problem hai")
        return ""
    except sr.UnknownValueError:
        print("❌ Could not understand - Please speak clearly")
        return ""
    except sr.WaitTimeoutError:
        print("⏱️ No speech detected")
        return ""
    except Exception as e:
        print(f"❌ Microphone error: {e}")
        return ""

# Test function
def test_microphone():
    """Quick test to verify microphone is working"""
    print("Testing microphone... Say something!")
    result = listen()
    if result:
        print(f"✅ Microphone working! You said: {result}")
        return True
    else:
        print("❌ Microphone test failed")
        return False