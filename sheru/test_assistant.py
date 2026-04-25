# test_assistant.py
from core.voice import speak, listen

def quick_test():
    print("=" * 50)
    print("Testing Sheru Assistant")
    print("=" * 50)
    
    # Test speaking
    speak("Testing complete assistant!")
    
    # Test listening
    print("\nPlease say something (you have 5 seconds)...")
    command = listen()
    
    if command:
        print(f"\n✅ Assistant working! You said: {command}")
        speak(f"Main ne sun liya: {command}")
        return True
    else:
        print("\n❌ Still having issues with voice recognition")
        print("\nTroubleshooting tips:")
        print("1. Speak clearly and loudly")
        print("2. Check if your headset is properly connected")
        print("3. Make sure realme Buds T310 is selected as input device in Windows")
        return False

if __name__ == "__main__":
    quick_test()