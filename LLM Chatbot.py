from transformers import pipeline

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
        print("Welcome to the Chatbot! Type 'exit' to end the conversation.")
        while True:
            user_input = input("You: ")
            if user_input.lower() == 'exit':
                break
            bot_response = self.chatbot.chat(user_input)
            print(f"Bot: {bot_response}")
            self.memory.add_to_memory(user_input, bot_response)
        self.memory.memoryfile()

bot = Chatbot()
mem = chatmemory()
gui = chatgui(bot, mem)
gui.start_chat()
