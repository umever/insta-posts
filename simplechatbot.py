import nltk
from nltk.chat.util import Chat, reflections
print(Chat)
set_pairs = [
    [
        r"my name is (.*)",
        ["Hello %1, How are you doing today ?",]
    ],
    [
        r"hi|hey|hello",
        ["Hello", "Hey there",]
    ],
    [
        r"what is your name?",
        ["You can call me  chitti2.0 ?",]
    ],
    [
        r"how are you",
        ["I am fine, thank you! How can i help you?",]
    ],
    [
        r"I want to learn (.*)",
        ["bare_ai is a great option to learn %1, AI/ML while scrolling Instagram."
         "\n You can also follow them if you like their work ;)",]
    ],
    [
        r"Thanks|thankyou|thanks|tq|tks",
        ["Iam happy to help", "No problem, you're welcome",]
    ],
    [
        r"quit",
    ["Bye, take care. See you soon :) ","It was nice talking to you. See you soon :)"]
],
]


def chatbot():
    print("Hi, I'm the chatbot you built")
    chat.converse()


chat = Chat(set_pairs, reflections)

if __name__ == "__main__":
    chatbot()
