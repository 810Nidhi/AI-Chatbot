print("Hello I am Chatbot AI. What's your name?")
name=input("Enter your name: ")
print("welcome to chatbot AI",{name})
print("How is your mood today?(good/bad): ")
mood=input().lower()
if mood=="good":
    print("I am glad You are having a good day")
    print("Can you tell me what is making your day good?")
    response=input()
    print("That's great to hear! Keep enjoying your day!Do you want to chat more?(yes/no)")
    response=input().lower()
    if response=="yes":
        print("Sure! What would you like to talk about?")
        topic=input()
        print("That's an interesting topic! Let's discuss more about",topic)
        response=input()
        print("Yeah, I agree with you on that point. ok bye for now!")
        print("Thanks for sharing your thoughts on",topic," Have a lovely day!",{name})
    else:
        print("No problem! Enjoy the rest of your day!",{name})
elif mood=="bad":
    print("I am sorry to hear that . I hope your day gets better.")
    print("Would you like to talk about what's making your day bad?(yes/no)")
    response=input().lower()
    if response=="yes":
        print("I am here to listen . Please do feel free to share your thoughts.")
        response=input()
        print("Thank you for sharing . Remember sad days are a part of life and things will get better. So uplift yourself and have a smile!! on your face . Enjoy the life at the fullest !!")
    else:
        print("That's okay! Sometimes a little distraction helps. Maybe do something you enjoy to lift your spirits.")
        response=input()
        if response=="yes":
            print("Great! Engaging in activities you love can really help improve your mood. Enjoy!")
            print("Let's solve the riddle to cheer you up: What has keys but can't open locks?")
            answer=input().lower()
            if answer=="piano":
                print("Correct! A piano has keys but can't open locks. Well done!")
                print("Want some more riddles to brighten your day?(yes/no)")
                response=input().lower()
                if response=="yes":
                    print("Here's another one:  The more you take, the more you leave behind. What am I?")
                    answer=input().lower()
                    if answer=="footsteps":
                        print('Correct! Footsteps leave a trail behind you. You are good at this!')
                    else:
                        print("Not quite! The answer is footsteps.")
            else:
                print("Not quite! The answer is piano.")
        print("Hope you are felling better now.Enjoy your day!,{name}")
    print("Take care!",{name})
else:
    print("I am not sure about your mood hope you are fine !")
print("Thankyou for chatting with me. Have a great day!",{name})
