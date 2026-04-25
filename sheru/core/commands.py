# core/commands.py
from features.system_control import *
from features.browser_controls import *
from features.youtube_controller import youtube
from features.mouse_controller import mouse
import webbrowser

def execute_intent(intent, command=None):
    
    # YouTube Advanced Controls
    if intent == "youtube_search":
        if command:
            query = command.replace("youtube", "").replace("search", "").replace("pe", "").strip()
            result = youtube.search(query)
            return result
        return "Kya search karna hai?"
    
    elif intent == "yt_video_1":
        youtube.play_video_by_number(1)
        return "Pehla video play kar raha hoon"
    
    elif intent == "yt_video_2":
        youtube.play_video_by_number(2)
        return "Dusra video play kar raha hoon"
    
    elif intent == "yt_video_3":
        youtube.play_video_by_number(3)
        return "Teesra video play kar raha hoon"
    
    elif intent == "yt_video_4":
        youtube.play_video_by_number(4)
        return "Chautha video play kar raha hoon"
    
    elif intent == "yt_play_selected":
        return youtube.play_selected()
    
    elif intent == "yt_pause":
        return youtube.pause()
    
    elif intent == "yt_resume":
        return youtube.resume()
    
    elif intent == "yt_next":
        return youtube.next_video()
    
    elif intent == "yt_previous":
        return youtube.previous_video()
    
    elif intent == "yt_volume_up":
        return youtube.volume_up()
    
    elif intent == "yt_volume_down":
        return youtube.volume_down()
    
    elif intent == "yt_mute":
        return youtube.mute()
    
    elif intent == "yt_fullscreen":
        return youtube.full_screen()
    
    elif intent == "yt_exit_fullscreen":
        return youtube.exit_full_screen()
    
    elif intent == "yt_like":
        return youtube.like_video()
    
    elif intent == "yt_subscribe":
        return youtube.subscribe()
    
    # Mouse Controls
    elif intent == "mouse_click":
        return mouse.click_now()
    
    elif intent == "mouse_double_click":
        return mouse.double_click()
    
    elif intent == "mouse_right_click":
        return mouse.right_click()
    
    elif intent == "mouse_up":
        return mouse.move_mouse("up")
    
    elif intent == "mouse_down":
        return mouse.move_mouse("down")
    
    elif intent == "mouse_left":
        return mouse.move_mouse("left")
    
    elif intent == "mouse_right":
        return mouse.move_mouse("right")
    
    elif intent == "mouse_scroll":
        return mouse.scroll("up")
    
    # Original commands
    elif intent == "open_chrome":
        open_chrome()
        return "Chrome khol raha hoon"
    
    elif intent == "shutdown":
        return "confirm_shutdown"
    
    elif intent == "screenshot":
        return screenshot()
    
    return None