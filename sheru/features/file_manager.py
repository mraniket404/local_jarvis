import os

def open_desktop():
    os.startfile(r"C:\Users\Aniket\Desktop")
    return "Opening Desktop"

def open_downloads():
    os.startfile(r"C:\Users\Aniket\Downloads")
    return "Opening Downloads"

def open_custom(path):
    try:
        os.startfile(path)
        return "Opening folder"
    except:
        return "Folder not found"