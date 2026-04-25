# features/mouse_controller.py
import pyautogui
import time

pyautogui.FAILSAFE = True  # Agar mouse top-left corner pe jaye to fail

class MouseController:
    def __init__(self):
        self.screen_width, self.screen_height = pyautogui.size()
    
    def click_now(self, x=None, y=None):
        """Current position pe click"""
        if x and y:
            pyautogui.click(x, y)
            return f"({x}, {y}) pe click kiya"
        else:
            pyautogui.click()
            return "Current position pe click kiya"
    
    def double_click(self):
        """Double click"""
        pyautogui.doubleClick()
        return "Double click kiya"
    
    def right_click(self):
        """Right click"""
        pyautogui.rightClick()
        return "Right click kiya"
    
    def move_mouse(self, direction, distance=50):
        """Mouse move karo"""
        x, y = pyautogui.position()
        
        if direction in ["up", "upper", "top"]:
            pyautogui.moveTo(x, y - distance)
            return "Mouse up move kiya"
        elif direction in ["down", "lower", "bottom"]:
            pyautogui.moveTo(x, y + distance)
            return "Mouse down move kiya"
        elif direction in ["left"]:
            pyautogui.moveTo(x - distance, y)
            return "Mouse left move kiya"
        elif direction in ["right"]:
            pyautogui.moveTo(x + distance, y)
            return "Mouse right move kiya"
        return "Direction samajh nahi aaya"
    
    def scroll(self, direction):
        """Scroll karo"""
        if direction in ["up", "down", "top", "bottom", "end"]:
            pyautogui.scroll(3)  # Scroll up
            if direction in ["down", "bottom"]:
                pyautogui.scroll(-3)  # Scroll down
            return f"{direction} scroll kiya"
        return "Scroll direction samajh nahi aaya"
    
    def click_on_video(self):
        """YouTube video pe click"""
        pyautogui.click(x=800, y=300)  # Center position
        return "Video pe click kiya"

# Global instance
mouse = MouseController()