from features.system_control import *
from features.file_manager import *
import webbrowser

def execute_intent(intent):

    if intent == "open_chrome":
        open_chrome()
        return "Chrome khol raha hoon"

    elif intent == "open_youtube":
        webbrowser.open("https://youtube.com")
        return "YouTube khol raha hoon"

    elif intent == "open_google":
        webbrowser.open("https://google.com")
        return "Google khol raha hoon"

    elif intent == "open_vscode":
        open_vscode()
        return "VS Code khol raha hoon"

    elif intent == "volume_up":
        volume_up()
        return "Volume badha diya"

    elif intent == "volume_down":
        volume_down()
        return "Volume kam kar diya"

    elif intent == "screenshot":
        return screenshot()

    elif intent == "open_desktop":
        return open_desktop()

    elif intent == "open_downloads":
        return open_downloads()

    elif intent == "shutdown":
        return "confirm_shutdown"

    elif intent == "restart":
        restart()
        return "Restart kar raha hoon"

    return None