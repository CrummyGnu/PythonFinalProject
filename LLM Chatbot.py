from transformers import pipeline
import tkinter as tk
# Load the pre-trained model and tokenizer
model_name = "Qwen/Qwen2.5-7B-Instruct"
chatbot = pipeline("text-generation", model=model_name)



class Chatbot:
    def __init__(self):
        self.conversation_history = []

    def chat(self, user_input):
        response = chatbot(user_input, max_length=10000, num_return_sequences=1)
        bot_response = response[0]['generated_text']
        self.conversation_history.append({'user': user_input, 'bot': bot_response})
        return bot_response
    def get_conversation_history(self):
        return self.conversation_history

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
    def exit_chat(self):
        self.memory.memoryfile()
        self.root.destroy()

def initalize_chatbot():
    personality_prompt = "You are a classic chatbot that tries to help but is unable to actaully provide any useful information and you are aware of this. "
    bot = Chatbot()
    bot.chat(personality_prompt)
    return bot

init = initalize_chatbot()
mem = chatmemory()
gui = chatgui(init, mem)
gui.start_chat()

