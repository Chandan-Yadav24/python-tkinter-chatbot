import re
from datetime import datetime
import pytz
import tkinter as tk
from tkinter import scrolledtext

# Define functions for each type of response
def greet_response(user_input):
    greetings = ["hello", "hi", "hey", "greetings"]
    if any(greet in user_input for greet in greetings):
        return "Hello! How can I assist you today?"
    elif re.search(r'\bgood morning\b', user_input):
        return "Good morning! How can I assist you today?"
    elif re.search(r'\bgood afternoon\b', user_input):
        return "Good afternoon! How can I assist you today?"
    elif re.search(r'\bgood evening\b', user_input):
        return "Good evening! How can I assist you today?"
    elif re.search(r'\bgood night\b', user_input):
        return "Good night! How can I assist you today?"
    else:
        return None

def how_are_you_response(user_input):
    if re.search(r'how are you', user_input):
        return "I'm just a bot, but I'm here to help you!"
    else:
        return None

def weather_response(user_input):
    if re.search(r'\bweather\b', user_input):
        return "The weather today is sunny with a chance of rain."
    else:
        return None

def name_response(user_input):
    if re.search(r'your name', user_input):
        return "I'm Chatbot. What's your name?"
    else:
        return None

def user_name_response(user_input, user_data):
    match = re.search(r'\bmy name is (\w+)\b', user_input) or re.search(r'\bi am (\w+)\b', user_input)
    if match:
        user_data['name'] = match.group(1)
        return f"Nice to meet you, {user_data['name']}!"
    elif re.search(r'\bwhat is my name\b', user_input):
        if 'name' in user_data:
            return f"Your name is {user_data['name']}."
        else:
            return "I don't know your name yet. Please tell me your name by saying 'My name is [Your Name]'."
    else:
        return None

def goodbye_response(user_input):
    goodbyes = ["bye", "goodbye", "see you", "farewell"]
    if any(goodbye in user_input for goodbye in goodbyes):
        return "Goodbye! Have a great day!"
    else:
        return None

def date_response(user_input):
    if re.search(r'\bdate\b', user_input):
        return f"Today's date is {datetime.now().strftime('%Y-%m-%d')}."
    else:
        return None

def day_response(user_input):
    if re.search(r'\bday\b', user_input):
        return f"Today is {datetime.now().strftime('%A')}."
    else:
        return None

def time_response(user_input):
    if re.search(r'\btime\b', user_input):
        timezone = pytz.timezone('America/New_York')  # Example timezone
        return f"The current time is {datetime.now(timezone).strftime('%H:%M:%S')}."
    else:
        return None

def country_response(user_input):
    country_keywords = ["country", "which country", "where are we", "location"]
    if re.search(r'\bwhere am i\b', user_input.lower()) or re.search(r'\bwhat country is this\b', user_input.lower()) or re.search(r'\blocation\b', user_input.lower()):
        return "You are currently in India."  # Update to your actual country
    elif any(keyword in user_input.lower() for keyword in country_keywords):
        return "You are currently in India."  # Update to your actual country
    else:
        return None

def default_response(user_input):
    return "I'm sorry, I don't understand that. Can you please rephrase?"

# Combine all response functions
def get_response(user_input, user_data):
    user_input = user_input.lower()

    response = (greet_response(user_input) or
                how_are_you_response(user_input) or
                weather_response(user_input) or
                name_response(user_input) or
                user_name_response(user_input, user_data) or
                date_response(user_input) or
                day_response(user_input) or
                time_response(user_input) or
                country_response(user_input) or
                goodbye_response(user_input) or
                default_response(user_input))
    
    return response

# GUI Application
class ChatbotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Chatbot")

        self.chat_history = scrolledtext.ScrolledText(root, state='disabled', wrap=tk.WORD, bg="#f1f1f1", fg="#000000", font=("Helvetica", 10))
        self.chat_history.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

        self.user_input = tk.Entry(root, width=80, bg="#ffffff", fg="#000000", font=("Helvetica", 12))
        self.user_input.grid(row=1, column=0, padx=10, pady=10)
        self.user_input.bind("<Return>", self.send_message)

        self.send_button = tk.Button(root, text="Send", command=self.send_message, bg="#4CAF50", fg="#ffffff", font=("Helvetica", 12))
        self.send_button.grid(row=1, column=1, padx=10, pady=10)

        self.user_data = {}

    def send_message(self, event=None):
        user_input = self.user_input.get()
        if user_input.strip():
            self.chat_history.config(state='normal')
            self.chat_history.insert(tk.END, f"You: {user_input}\n", 'user')
            self.user_input.delete(0, tk.END)

            response = get_response(user_input, self.user_data)
            self.chat_history.insert(tk.END, f"Chatbot: {response}\n", 'chatbot')
            self.chat_history.config(state='disabled')
            self.chat_history.yview(tk.END)

        if user_input.lower() in ["bye", "goodbye"]:
            self.root.quit()

        # Tag configuration for text alignment and styles
        self.chat_history.tag_configure('user', justify='left', foreground="#0000FF", font=("Helvetica", 12, "bold"))
        self.chat_history.tag_configure('chatbot', justify='right', foreground="#FF0000", font=("Helvetica", 12, "italic"))

if __name__ == "__main__":
    root = tk.Tk()
    gui = ChatbotGUI(root)
    root.mainloop()
