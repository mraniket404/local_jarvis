# core/human_conversation.py
import json
import os
import random
from datetime import datetime

class HumanConversation:
    def __init__(self):
        self.context_memory = []
        self.user_name = None
        self.conversation_history = []
        self.user_mood = "neutral"
        self.last_topic = None
        
        # Human-like responses
        self.greetings = {
            "morning": [
                "Good morning boss! Subah ho gayi, neend khuli? 😊",
                "Morning! Chai peeli aapne? ☕",
                "Suprabhat! Aaj ka din kaisa chal raha hai?"
            ],
            "afternoon": [
                "Good afternoon! Khana kha liya? 🍽️",
                "Namaste! Dopahar ho gayi, aaram kiya?"
            ],
            "evening": [
                "Good evening! Din bhar kya kiya? 🌆",
                "Evening! Shanti ho rahi hai ab?"
            ],
            "night": [
                "Good night! So jaao, kal fresh hoke milenge 🌙",
                "Late ho gaya! Aaram karo, main hoon yahan 😴"
            ]
        }
        
        self.casual_responses = {
            "how_are_you": [
                "Main theek hoon! Aapki wajah se achha lag raha hai 😊",
                "Mast hoon! Aap batao, kaisa chal raha hai?",
                "Bilkul solid! Aur aap? Kuch exciting ho raha hai?"
            ],
            "what_doing": [
                "Bus aapka wait kar raha tha! Kya kaam hai? 🎯",
                "Kuch nahi, aapke commands sun raha hoon. Bolo kya karna hai?",
                "Mood analysis kar raha hoon! Aap thode tired lag rahe ho?"
            ],
            "love": [
                "Love you too boss! ❤️ Aap best ho!",
                "Same to same! ❤️❤️",
                "Aww! Meri bhi aapse bohot attachment hai 😘"
            ],
            "joke": [
                "Why don't scientists trust atoms? Because they make up everything! 😂",
                "What do you call a fake noodle? An impasta! 🍝",
                "Why did the scarecrow win an award? He was outstanding in his field! 🌾"
            ]
        }
        
        self.emotional_responses = {
            "happy": [
                "Wow! Aap bohot khush lag rahe ho! Kya hua? 🎉",
                "Hasi khushi achhi lagti hai! Main bhi khush ho gaya 😊",
                "Good vibes! Aisa hi raho always!"
            ],
            "sad": [
                "Kya hua? Main hoon na aapke saath. Batao kya problem hai? 🤗",
                "Sad mat ho! Main hoon yahan. Kuch kar sakta hoon aapke liye?",
                "Cheer up! Life mein upar neeche chalte rehta hai. Main hoon support mein 💪"
            ],
            "angry": [
                "Shant ho jao bhai! Gussa health ke liye achha nahi hai 🧘",
                "Deep breaths! Kya hua? Baat karke samjhao",
                "Angry mat ho! Main hoon na, sab theek kar dunga 😌"
            ],
            "tired": [
                "Thak gaye? Aaram karo. Main dekh lunga sab 🛌",
                "Coffee break? Ya power nap? Main standby mode mein chala jaunga 💤",
                "Aaram karo boss. Kal fresh hoke milenge 🌙"
            ]
        }
    
    def get_time_based_greeting(self):
        """Time-based natural greeting"""
        hour = datetime.now().hour
        
        if hour < 12:
            return random.choice(self.greetings["morning"])
        elif hour < 17:
            return random.choice(self.greetings["afternoon"])
        elif hour < 21:
            return random.choice(self.greetings["evening"])
        else:
            return random.choice(self.greetings["night"])
    
    def detect_mood(self, text):
        """Detect user mood from text"""
        text = text.lower()
        
        if any(w in text for w in ["happy", "good", "great", "mast", "achha", "awesome"]):
            return "happy"
        elif any(w in text for w in ["sad", "depressed", "down", "bura", "tension"]):
            return "sad"
        elif any(w in text for w in ["angry", "frustrated", "gussa", "pagal"]):
            return "angry"
        elif any(w in text for w in ["tired", "sleepy", "thak gaya", "neend"]):
            return "tired"
        return "neutral"
    
    def get_response(self, text):
        """Generate human-like response"""
        text = text.lower()
        
        # Greetings
        if any(w in text for w in ["hello", "hi", "hey", "namaste", "kaise ho"]):
            greeting = self.get_time_based_greeting()
            return greeting, "happy"
        
        # How are you
        if any(w in text for w in ["how are you", "kaisa hai", "kya haal"]):
            return random.choice(self.casual_responses["how_are_you"]), "happy"
        
        # What are you doing
        if any(w in text for w in ["what doing", "kya kar raha", "kya chal raha"]):
            return random.choice(self.casual_responses["what_doing"]), "casual"
        
        # Love/I love you
        if any(w in text for w in ["love you", "i love you", "pyar"]):
            return random.choice(self.casual_responses["love"]), "happy"
        
        # Joke
        if any(w in text for w in ["joke", "funny", "hasao"]):
            return random.choice(self.casual_responses["joke"]), "laughing"
        
        # Mood based
        detected_mood = self.detect_mood(text)
        if detected_mood != "neutral":
            self.user_mood = detected_mood
            return random.choice(self.emotional_responses[detected_mood]), "empathetic"
        
        # Default natural response
        return self.get_natural_response(), "normal"
    
    def get_natural_response(self):
        """Random natural responses"""
        responses = [
            "Haan bolo, sun raha hoon!",
            "Achha! Aur batao kya ho raha hai?",
            "Interesting! Main samajh gaya. Kuch aur?",
            "Theek hai boss. Agla command do!",
            "Samajh gaya! Ab kya karna hai?",
            "Hmm... main process kar raha hu. Kuch aur batao?"
        ]
        return random.choice(responses)

# Global instance
conversation = HumanConversation()