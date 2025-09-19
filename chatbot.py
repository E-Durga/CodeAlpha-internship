def chatbot():
    greeting = str(input("Enter your greetings:")).lower()
    if (greeting=="hello"):
        print("bot:Hi")
    elif(greeting=="how are you"):
        print("bot:I am fine,thanks")
    elif(greeting=="bye"):
        print("bot:Good bye")
    else:
        print("bot:Sorry,I have no response")
chatbot()        
        
