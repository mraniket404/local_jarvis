from transformers import pipeline
from ai.memory import load_memory, update_memory
import random

chatbot = pipeline("text-generation", model="microsoft/DialoGPT-medium")

def ask_ai(prompt):
    try:
        memory = load_memory()

        context = ""
        for m in memory:
            context += f"User: {m['user']}\nSheru: {m['bot']}\n"

        full_prompt = context + f"User: {prompt}\nSheru:"

        response = chatbot(
            full_prompt,
            max_new_tokens=60,
            pad_token_id=50256
        )

        reply = response[0]['generated_text'].split("Sheru:")[-1].strip()

        # 🔥 personality add
        followups = [
            "Aur bata kya chal raha hai?",
            "Aur kuch help chahiye?",
            "Aur kya karu tere liye?",
            "Kuch aur bolna hai kya?"
        ]

        reply = reply + " " + random.choice(followups)

        update_memory(prompt, reply)

        return reply

    except Exception as e:
        print("AI ERROR:", e)
        return "Thoda samajh nahi aaya, fir bol"