def detect_intent(command):
    command = command.lower()
    
    # 🖥️ Apps
    if any(w in command for w in ["chrome", "browser", "internet", "google chrome"]):
        return "open_chrome"
    
    if any(w in command for w in ["youtube", "video", "gaana", "song", "music"]):
        return "open_youtube"
    
    if any(w in command for w in ["code", "vs code", "visual studio"]):
        return "open_vscode"
    
    # ⚙️ System
    if any(w in command for w in ["shutdown", "band kar", "computer band"]):
        return "shutdown"
    
    if any(w in command for w in ["restart", "reboot", "restart kar"]):
        return "restart"
    
    # 🔊 Volume
    if any(w in command for w in ["volume up", "awaz badhao", "increase volume", "tez karo"]):
        return "volume_up"
    
    if any(w in command for w in ["volume down", "awaz kam", "decrease volume", "dheere karo"]):
        return "volume_down"
    
    # 📸 Screenshot
    if any(w in command for w in ["screenshot", "photo le", "screen capture", "snapshot"]):
        return "screenshot"
    
    # 📂 Files
    if "desktop" in command and "open" in command:
        return "open_desktop"
    
    if "downloads" in command and "open" in command:
        return "open_downloads"
    
    # 🌐 Google
    if any(w in command for w in ["google", "search", "search karo"]):
        return "open_google"
    
    return "chat"