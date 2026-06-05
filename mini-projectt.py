#AI chat buddy

import datetime
import time

presenthour= datetime.datetime.now().hour
if 5<= presenthour <=10:
    print("good morning")
else:
    print("good evening")
     

print("Namaste🤗! Welcome to rule-based AI chatbot.")
print("You can ask me basic questions and type BYE to exit from the chat")

#chatbot memory creation
responses={
    "hello":"hellooo! How can i help you?",
    "who are you":"I am your AI chatbot friend",
    "how are you":"I am so fine!"
}

def resp(userq):
    userq=userq.lower()
    for eachkey in responses:
        if eachkey in userq:
            return responses[eachkey]
    return "i am not able to tell you that yet."

#take user input
while True:
    userin=input("please ask your question")
    reply=resp(userin)
    print("bot response: ",reply)

    if "bye" in userin.lower():
        break
    