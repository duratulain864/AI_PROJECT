try:
    input = raw_input  # for very old Python 2
except NameError:
    pass


#  knowledge database (5+ intents)
reponses={"hi":"hello! how can i help you?",
          "hello!":"hi! how are you",
          "how are you ?": "i am  fine thank you and what about you",
          "i am fine":"thats great",
          "thank you!": "you are welcome",
         " bye":"have g good days"
          }
print("hello !i am your python chatbot")
while True:
   user_input=input("you:").lower()
   if user_input=="exit":
      print("chatbot!goodbye")
      break
   elif user_input in reponses:
      print("chatbot!", reponses[user_input])
   else:
      print("sorry , i did not get it")