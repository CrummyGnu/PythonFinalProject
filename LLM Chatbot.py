from transformers import pipeline
import tkinter as tk

# Load the pre-trained model
model_name = "Qwen/Qwen2.5-3B-Instruct"
chatbot = pipeline("text-generation", model=model_name, device=-1)  # Use device=0 for GPU, device=-1 for CPU
chathistory_file = "conversation_history.txt"


class Chatbot:
    def __init__(self, personality_prompt, conversation_history=None):
        self.conversation_history = conversation_history if conversation_history is not None else []
        self.messages = [{"role": "system", "content": personality_prompt}]
        for entry in self.conversation_history:
            self.messages.append({"role": "user", "content": entry["user"]})
            self.messages.append({"role": "assistant", "content": entry["bot"]})

    def chat(self, user_input):
        self.messages.append({"role": "user", "content": user_input})
        response = chatbot(
            self.messages,
            max_new_tokens=150,
            max_length=300,
            num_return_sequences=1,
            return_full_text=False,
        )
        bot_response = response[0]["generated_text"]
        self.messages.append({"role": "assistant", "content": bot_response})
        self.conversation_history.append({'user': user_input, 'bot': bot_response})
        return bot_response
    def get_conversation_history(self):
        return self.conversation_history
    def write_conversation_history( self, user, bot):
        with open(chathistory_file, "a") as f:
            f.write(f"User: {user}\n")
            f.write(f"Bot: {bot}\n\n")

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
            self.chatbot.write_conversation_history(user_input, bot_response)
    def exit_chat(self):
        self.chatbot.write_conversation_history()
        self.root.destroy()

def initalize_chatbot():
    personality_prompt = (
        "You are a Chatbot that is built with AI you are made to remember previous conversation if you have the information present and are asked for it you will provide it." \
        "You help users with questions and check back in chat history to pull information if it is present. "
    )
    
    
    
    conversation_history = []
    inject_memory = input("Do you want to inject previous conversation history into the chatbot? (y/n): ")
    if inject_memory.lower() == "y":
        try:
            with open(chathistory_file, "r") as f:
                conversation_history = []
                lines = f.readlines()
                for i in range(0, len(lines), 3):
                    if i + 1 >= len(lines):
                        break
                    user_line = lines[i].strip()
                    bot_line = lines[i + 1].strip()
                    if user_line.startswith("User: ") and bot_line.startswith("Bot: "):
                        user_input = user_line[len("User: "):]
                        bot_response = bot_line[len("Bot: "):]
                        conversation_history.append({'user': user_input, 'bot': bot_response})
            print("Previous conversation history loaded.")
        except FileNotFoundError:
            print("No previous conversation history found.")
            conversation_history = []
    chatbot = Chatbot(personality_prompt, conversation_history)
    return chatbot

init = initalize_chatbot()
gui = chatgui(init)
gui.start_chat()

