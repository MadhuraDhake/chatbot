'''
Experiment No: 05
Title of Experiment: Develop an elementary chatbot for any suitable customer
interaction application'''


import nltk
from nltk.chat.util import Chat, reflections

# Define patterns and responses
pairs = [
    [r"hi|hello|hey", 
     ["Hello! Welcome to our service. How can I help you today?", 
      "Hi there! How can I assist you?"]],

    [r"(tell me about|information about|products)", 
     ["We offer a wide range of products. Could you specify which category interests you?", 
      "Our products are listed on our website. Do you want a link?"]],

    [r"(pricing|price|cost)", 
     ["Our pricing details are available on our website. Would you like me to provide a link?", 
      "We offer competitive prices. Do you want me to send you the details?"]],

    [r"(support|help|customer service)", 
     ["Sure! I can connect you to our support team. Please provide your email or contact number.", 
      "Our support team is ready to help. How can I assist you?"]],

    [r"how are you|how is it going", 
     ["I'm just a bot, but I'm here to help you!", 
      "I am doing great! How can I assist you today?"]],

    [r"bye|exit|quit", 
     ["Goodbye! Have a great day!", 
      "Thanks for visiting. See you next time!"]],

    [r"(.*)", 
     ["I'm sorry, I didn't understand that. Can you please rephrase?", 
      "Could you clarify your question?"]]
]

# Custom Chat class to add "You:" prefix
class CustomChat(Chat):
    def converse(self, quit="quit"):
        print("Customer Service Chatbot (type 'bye' or 'exit' to quit)")
        while True:
            user_input = input("You: ")
            if user_input.lower() in ["bye", "exit", "quit"]:
                print("Bot: Goodbye! Have a great day!")
                break
            response = self.respond(user_input)
            print(f"Bot: {response}")

# Run the chatbot
if __name__ == "__main__":
    nltk.download('punkt')  # Required for tokenization
    chatbot = CustomChat(pairs, reflections)
    chatbot.converse()
