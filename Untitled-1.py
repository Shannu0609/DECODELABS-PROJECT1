print("Welcome to shanmukhasai AI bot")
while True:
    user_input = input("you: ").strip().lower()
    if user_input in ["hi", "hello", "hey"]:
        print("Hello! How can I assist you today?")
    elif user_input in ["how are you", "how are you doing"]:
        print("I'm doing well, thank you for asking!")
    elif user_input in ["what is your name", "who are you"]:
        print("I am shanmukhasai AI bot, your virtual assistant.")
    elif user_input in ["what can you do", "what are your capabilities"]:
        print("I can assist you with various tasks, answer questions, and provide information on a wide range of topics.")
    elif user_input in ["bye", "goodbye", "see you later"]:
        print("Goodbye! Have a great day!")
    elif user_input in ["college name"] :
        print("I am a student of Kalasalingam Academy of Research and Education")
        break
    else:
        print("I'm sorry, I didn't understand that. Can you please rephrase?") 