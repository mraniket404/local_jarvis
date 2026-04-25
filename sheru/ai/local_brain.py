# ai/local_brain.py - Smart conversation
import random
import json
import os

class SmartBrain:
    def __init__(self):
        self.knowledge_base = self.load_knowledge()
        self.conversation_context = []
    
    def load_knowledge(self):
        """Load common responses"""
        return {
            "creator": "Maine Aniket bhai ne banaya hai! Unka idea hai mera 💡",
            "purpose": "Main aapka personal assistant hoon. Apps kholna, search karna, baaten karna sab aata hai! 🚀",
            "features": "Main YouTube chalata hoon, Google search karta hoon, volume control karta hoon, aur aapse baat karta hoon!",
            "weather": "Mujhe weather nahi pata, main local assistant hoon. Google pe search kar sakte ho ☁️",
            "help": "Kaho kya karna hai! YouTube, Google, apps, ya general baaten. Main hoon yahan 🎯"
        }
    
    def ask(self, prompt):
        """Smart response"""
        prompt_lower = prompt.lower()
        
        # Creator
        if "who made you" in prompt_lower or "kisne banaya" in prompt_lower:
            return self.knowledge_base["creator"]
        
        # Purpose
        if "what can you do" in prompt_lower or "kya kar sakta hai" in prompt_lower:
            return self.knowledge_base["purpose"]
        
        # Help
        if "help" in prompt_lower or "madad" in prompt_lower:
            return self.knowledge_base["help"]
        
        # Call me by name
        if "call me" in prompt_lower or "mera naam" in prompt_lower:
            name = prompt.replace("mera naam", "").replace("call me", "").strip()
            if name:
                return f"Achha! Main aapko {name} bulunga. Kya help chahiye? 😊"
        
        return None

brain = SmartBrain()

def ask_ai(prompt):
    """Main AI function"""
    # Try smart brain first
    smart_response = brain.ask(prompt)
    if smart_response:
        return smart_response
    
    # Use conversation engine
    from core.human_conversation import conversation
    response, emotion = conversation.get_response(prompt)
    return response