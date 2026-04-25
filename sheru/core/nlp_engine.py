# core/nlp_engine.py - COMPLETE REPLACEMENT
def detect_intent(command):
    command = command.lower().strip()
    
    print(f"🔍 Debug: Analyzing '{command}'")  # Debug line
    
    # ========== YOUTUBE COMMANDS ==========
    if "open youtube" in command or "youtube khol" in command:
        print("✅ Matched: open_youtube")
        return "open_youtube"
    
    if "youtube" in command and "search" in command:
        print("✅ Matched: youtube_search")
        return "youtube_search"
    
    # ========== BROWSER COMMANDS ==========
    if "open chrome" in command or "chrome khol" in command:
        print("✅ Matched: open_chrome")
        return "open_chrome"
    
    if "open google" in command or "google khol" in command:
        print("✅ Matched: open_google")
        return "open_google"
    
    # ========== FILE COMMANDS ==========
    if "open desktop" in command or "desktop khol" in command:
        print("✅ Matched: open_desktop")
        return "open_desktop"
    
    if "open downloads" in command or "downloads khol" in command:
        print("✅ Matched: open_downloads")
        return "open_downloads"
    
    # ========== SYSTEM COMMANDS ==========
    if "volume up" in command or "awaz badhao" in command:
        print("✅ Matched: volume_up")
        return "volume_up"
    
    if "volume down" in command or "awaz kam" in command:
        print("✅ Matched: volume_down")
        return "volume_down"
    
    if "screenshot" in command:
        print("✅ Matched: screenshot")
        return "screenshot"
    
    if "shutdown" in command or "band kar" in command:
        print("✅ Matched: shutdown")
        return "shutdown"
    
    # ========== MEDIA COMMANDS ==========
    if "play" in command and ("song" in command or "gaana" in command):
        print("✅ Matched: play_song")
        return "play_song"
    
    # ========== DEFAULT ==========
    print("❌ No match, returning chat")
    return "chat"