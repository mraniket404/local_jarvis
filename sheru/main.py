from core.voice import speak, listen
from core.nlp_engine import detect_intent
from core.commands import execute_intent
from features.system_control import shutdown
from ai.local_brain import ask_ai
from config import ASSISTANT_NAME
import json
import os
import random

DATA_FILE = "user_data.json"

def save_user_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

def load_user_data():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def follow_up():
    return random.choice([
        "Aur batao?",
        "Aur kya karoon aapke liye?",
        "Kuch aur help chahiye?",
        "Aur kya chal raha hai?"
    ])

# Main execution
if __name__ == "__main__":
    speak(f"{ASSISTANT_NAME} ready hai boss 😎")
    
    while True:
        try:
            command = listen()
            
            if not command:
                continue
            
            # Wake word optional (Sheru bolo ya mat bolo)
            if ASSISTANT_NAME.lower() in command:
                command = command.replace(ASSISTANT_NAME.lower(), "").strip()
            
            # Exit commands
            if any(w in command for w in ["bye", "goodbye", "exit", "quit", "bye bye", "alvida"]):
                speak("Goodbye boss 😎")
                break
            
            # Greetings
            if any(w in command for w in ["hello", "hi", "kaise ho", "namaste", "hey", "hola"]):
                speak("Main mast hoon 😎 Aap batao kya chal raha hai?")
                continue
            
            # Memory system - Set name
            if "mera naam" in command and "kya" not in command:
                name = command.replace("mera naam", "").replace("hai", "").replace("hain", "").strip()
                if name:
                    save_user_data({"name": name})
                    speak(f"Thik hai {name}, yaad rakha. {follow_up()}")
                else:
                    speak("Apna naam properly boliye")
                continue
            
            # Memory system - Get name
            if "mera naam kya hai" in command or "mera naam kya" in command:
                data = load_user_data()
                if "name" in data:
                    speak(f"Aapka naam {data['name']} hai. {follow_up()}")
                else:
                    speak("Mujhe abhi nahi pata. Pehle apna naam bataiye")
                continue
            
            # Intent detection
            intent = detect_intent(command)
            print("INTENT:", intent)
            
            if intent != "chat":
                result = execute_intent(intent)
                
                if result == "confirm_shutdown":
                    speak("Confirm karo? Shutdown karna hai?")
                    confirm = listen()
                    if confirm and any(w in confirm for w in ["yes", "haan", "hana", "kar do", "karo", "ok", "okay"]):
                        shutdown()
                        speak("System band kar raha hoon")
                        break
                    else:
                        speak("Cancel kar diya")
                elif result:
                    speak(result + " " + follow_up())
            else:
                # AI conversation
                try:
                    reply = ask_ai(command)
                    speak(reply)
                except Exception as e:
                    print("AI ERROR:", e)
                    speak("AI abhi kaam nahi kar raha. Kuch aur poochiye?")
        
        except KeyboardInterrupt:
            speak("Goodbye boss 😎")
            break
        except Exception as e:
            print("ERROR:", e)
            speak("Kuch galat ho gaya, fir se try karo")