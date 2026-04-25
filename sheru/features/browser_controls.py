# features/browser_controls.py
import webbrowser
import urllib.parse

def youtube_search(query):
    """YouTube pe search karo"""
    encoded_query = urllib.parse.quote_plus(query)
    url = f"https://www.youtube.com/results?search_query={encoded_query}"
    webbrowser.open(url)
    return True

def google_search(query):
    """Google pe search karo"""
    encoded_query = urllib.parse.quote_plus(query)
    url = f"https://www.google.com/search?q={encoded_query}"
    webbrowser.open(url)
    return True

def play_song(song_name):
    """YouTube pe song play karo"""
    encoded_query = urllib.parse.quote_plus(song_name)
    url = f"https://www.youtube.com/results?search_query={encoded_query}"
    webbrowser.open(url)
    return True

def open_website(url):
    """Koi bhi website kholo"""
    if not url.startswith("http"):
        url = "https://" + url
    webbrowser.open(url)
    return True