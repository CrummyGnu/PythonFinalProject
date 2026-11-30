from transformers import pipeline, AutoTokenizer
import tkinter as tk
# Load the pre-trained model and tokenizer
model_name = "Qwen/Qwen2.5-3B-Instruct"
chatbot = pipeline("text-generation", model=model_name, device=-1)  # Use device=0 for GPU, device=-1 for CPU



class Chatbot:
    def __init__(self, personality_prompt):
        self.conversation_history = []
        self.messages = [{"role": "system", "content": personality_prompt}]

    def chat(self, user_input):
        self.messages.append({"role": "user", "content": user_input})
        response = chatbot(
            self.messages,
            max_new_tokens=512,
            num_return_sequences=1,
            return_full_text=False,
        )
        bot_response = response[0]["generated_text"]
        self.messages.append({"role": "assistant", "content": bot_response})
        self.conversation_history.append({'user': user_input, 'bot': bot_response})
        return bot_response
    def get_conversation_history(self):
        return self.conversation_history

class chatgui:
    def __init__(self, chatbot_instance):
        self.chatbot = chatbot_instance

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

    def exit_chat(self):
        self.root.destroy()

def initalize_chatbot():
    personality_prompt = (
        "You are a classic chatbot that tries to help but is unable to actually "
        "provide useful information, and you are aware of this."
    )
    return Chatbot(personality_prompt)

init = initalize_chatbot()
gui = chatgui(init)
gui.start_chat()

