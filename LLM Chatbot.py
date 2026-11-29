from transformers import pipeline
import tkinter as tk
# Load the pre-trained model and tokenizer
model_name = "Qwen/Qwen2.5-7B-Instruct"
chatbot = pipeline("text-generation", model=model_name)



class Chatbot:
    def __init__(self):
        self.conversation_history = []

    def chat(self, user_input):
        response = chatbot(user_input, max_length=1000, num_return_sequences=1)
        bot_response = response[0]['generated_text']
        self.conversation_history.append({'user': user_input, 'bot': bot_response})
        return bot_response
    def initalize_LMM(self):
        print("injecting personality")
        personality_prompt = "You are a classic chatbot that tries to help but at the end is not able to provide any useful informataion and you are aware of this."
        response = chatbot(personality_prompt, max_length=100, num_return_sequences=1)
        return response

class chatmemory:
    def __init__(self):
        self.memory = []

    def add_to_memory(self, user_input, bot_response):
        self.memory.append({'user': user_input, 'bot': bot_response})

    def get_memory(self):
        return self.memory

    def memoryfile(self):
        with open("chat_memory.txt", "w") as f:
            for entry in self.memory:
                f.write(f"User: {entry['user']}\nBot: {entry['bot']}\n\n")


class chatgui:
    def __init__(self, chatbot_instance, memory_instance):
        self.chatbot = chatbot_instance
        self.memory = memory_instance

    def start_chat(self):
        self.root = tk.Tk()
        self.root.title("Chatbot")

        self.chat_display = tk.Text(self.root, height=20, width=50)
        self.chat_display.pack()

        self.user_input = tk.Entry(self.root, width=50)
        self.user_input.pack()
        self.user_input.bind("<Return>", self.send_message)

        self.send_button = tk.Button(self.root, text="Send", command=self.send_message)
        self.send_button.pack()

        self.root.mainloop()

    def send_message(self, event=None):
        user_input = self.user_input.get()
        if user_input:
            self.user_input.delete(0, tk.END)
            bot_response = self.chatbot.chat(user_input)
            self.chat_display.insert(tk.END, f"You: {user_input}\n")
            self.chat_display.insert(tk.END, f"Bot: {bot_response}\n\n")
            self.memory.add_to_memory(user_input, bot_response)



bot = Chatbot()
mem = chatmemory()
gui = chatgui(bot, mem)
gui.start_chat()

