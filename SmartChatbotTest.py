from chatterbot import ChatBot

# from chatterbot.trainers import ListTrainer
from chatterbot.trainers import ChatterBotCorpusTrainer
from chatterbot.response_selection import get_random_response

# import os
uvbot = ChatBot('Bot', logic_adapters=[
    {
        'import_path': 'chatterbot.logic.BestMatch',
        'default_response': 'I am sorry, but I do not understand.',
        'response_selection_method': get_random_response,
        'maximum_similarity_threshold': 0.90
    },
    "chatterbot.logic.MathematicalEvaluation",

])
trainer = ChatterBotCorpusTrainer(uvbot)
trainer.train("chatterbot.corpus.english")

while True:
    message = input('You:')
    if message.strip() != 'Bye':
        reply = uvbot.get_response(message)
        print('ChatBot :', reply)
    if message.strip() == 'Bye':
        print('ChatBot:Bye')
        break
