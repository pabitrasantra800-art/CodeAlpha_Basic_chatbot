print("commands:Hi,I am good,I am not well")
def chatbot():
    while True:
        command=input("You: ").lower()
        if command == "hi":
            print("Hello how are you")
        elif command == "i am good":
            print("That's great ")
        elif command == "i am not well":
            print("Oh sorry")
        else:
            print("Pick the above commands")

chatbot()
