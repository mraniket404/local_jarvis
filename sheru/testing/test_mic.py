# test_mic.py
import speech_recognition as sr
import time

def test_microphone_with_index(mic_index=None):
    r = sr.Recognizer()
    
    try:
        # Use specific microphone or default
        if mic_index is not None:
            print(f"\n🎤 Testing microphone index {mic_index}...")
            mic = sr.Microphone(device_index=mic_index)
        else:
            print("\n🎤 Testing default microphone...")
            mic = sr.Microphone()
        
        with mic as source:
            print("   Adjusting for ambient noise (2 seconds)...")
            # Add timeout protection
            r.adjust_for_ambient_noise(source, duration=1)
            print(f"   Energy threshold set to: {r.energy_threshold}")
            
            print("\n   🗣️ Say something clearly (you have 5 seconds)...")
            print("   Speak now!")
            
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
            
            print("   🔍 Recognizing...")
            text = r.recognize_google(audio, language="en-IN")
            print(f"   ✅ Success! You said: \"{text}\"")
            return True
            
    except sr.RequestError:
        print("   ❌ Google API error - Check internet connection")
    except sr.UnknownValueError:
        print("   ❌ Could not understand - Speak clearly or check microphone volume")
    except sr.WaitTimeoutError:
        print("   ❌ No speech detected - Please speak louder/clearer")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    return False

if __name__ == "__main__":
    # List available input microphones only
    print("Available INPUT microphones:")
    print("-" * 40)
    for i, name in enumerate(sr.Microphone.list_microphone_names()):
        # Filter for input devices (typically have "Microphone", "Input", or "Headset")
        if any(keyword in name.lower() for keyword in ['microphone', 'input', 'headset']):
            print(f"  [{i}] {name}")
    
    print("-" * 40)
    print("\nTesting microphones one by one...")
    print("(Say something like 'hello' during each test)")
    print()
    
    # Try specific microphones that are likely to work
    likely_mics = [1, 7, 2, 8]  # USB mic and realme buds
    
    working_mic = None
    
    for mic_index in likely_mics:
        if test_microphone_with_index(mic_index):
            working_mic = mic_index
            print(f"\n🎉 SUCCESS! Microphone {mic_index} works!")
            break
        print(f"   Microphone {mic_index} failed, trying next...")
        time.sleep(1)  # Small delay between tests
    
    if working_mic is None:
        print("\n❌ No working microphone found. Check:")
        print("   1. Is your microphone plugged in?")
        print("   2. Is it selected as default in Windows?")
        print("   3. Check Windows microphone privacy settings")
    else:
        print(f"\n✅ Use microphone index {working_mic} in your config")