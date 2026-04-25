# features/youtube_controller.py
import webbrowser
import pyautogui
import time
import subprocess
import os

class YouTubeController:
    def __init__(self):
        self.youtube_opened = False
        self.current_tab = None
        
    def open_youtube(self):
        """YouTube kholo (same tab mein)"""
        if not self.youtube_opened:
            webbrowser.open("https://www.youtube.com")
            self.youtube_opened = True
            time.sleep(2)  # Wait for page to load
            return "YouTube khol diya"
        else:
            # Focus existing YouTube tab
            pyautogui.hotkey('ctrl', 'l')  # Address bar select
            time.sleep(0.3)
            pyautogui.write("https://www.youtube.com")
            pyautogui.press('enter')
            return "YouTube pe wapas le gaya"
    
    def search(self, query):
        """YouTube pe search karo"""
        # Open YouTube if not opened
        if not self.youtube_opened:
            self.open_youtube()
            time.sleep(2)
        
        # Click on search box
        pyautogui.click(x=400, y=100)  # YouTube search box position
        time.sleep(0.5)
        
        # Clear existing search
        pyautogui.hotkey('ctrl', 'a')
        pyautogui.press('backspace')
        
        # Type search query
        pyautogui.write(query)
        time.sleep(0.5)
        pyautogui.press('enter')
        time.sleep(3)  # Wait for results
        
        return f"YouTube pe {query} search kiya"
    
    def select_video(self, index):
        """Pehla, dusra, teesra video select karo"""
        # Press Tab to focus on results
        for i in range(5):
            pyautogui.press('tab')
            time.sleep(0.1)
        
        # Press down arrow for specific video
        for i in range(index):
            pyautogui.press('down')
            time.sleep(0.2)
        
        return f"{index+1}th video select kiya"
    
    def play_selected(self):
        """Selected video play karo"""
        pyautogui.press('enter')
        return "Video play kar raha hoon"
    
    def play_video_by_number(self, number):
        """Number bolne par video play karo"""
        self.select_video(number - 1)
        time.sleep(0.5)
        self.play_selected()
        return f"{number}th video play kar raha hoon"
    
    def pause(self):
        """Pause karo"""
        pyautogui.press('space')
        return "Video pause kar diya"
    
    def resume(self):
        """Resume karo"""
        pyautogui.press('space')
        return "Video resume kar diya"
    
    def next_video(self):
        """Next video (shift + N)"""
        pyautogui.hotkey('shift', 'n')
        return "Next video"
    
    def previous_video(self):
        """Previous video (shift + P)"""
        pyautogui.hotkey('shift', 'p')
        return "Previous video"
    
    def volume_up(self):
        """Volume up"""
        pyautogui.press('up')
        return "Volume up"
    
    def volume_down(self):
        """Volume down"""
        pyautogui.press('down')
        return "Volume down"
    
    def mute(self):
        """Mute karo"""
        pyautogui.press('m')
        return "Mute kar diya"
    
    def full_screen(self):
        """Full screen mode"""
        pyautogui.press('f')
        return "Full screen mode"
    
    def exit_full_screen(self):
        """Full screen exit"""
        pyautogui.press('esc')
        return "Full screen exit kiya"
    
    def like_video(self):
        """Like karo"""
        pyautogui.hotkey('shift', 'l')  # Actually 'l' key for like
        pyautogui.press('l')
        return "Video like kiya"
    
    def subscribe(self):
        """Subscribe karo"""
        pyautogui.hotkey('shift', 's')  # Tab to subscribe button
        pyautogui.press('tab', presses=5)
        pyautogui.press('enter')
        return "Subscribe kar diya"

# Global instance
youtube = YouTubeController()