questions = ("What is Python?",
             "Which function is used to display something in Python?",
             "Which symbol is used to create a comment in Python?",
             "Which of these is a Python variable assignment?",
             "Which function is used to get input from the user?",
             "What is the result of 2 + 3?",
             "Which data type is used for text in Python?",
             "Which keyword is used to create a condition in Python?",
             "Which loop can be used to go through items in a list?",
             "What does len() do?")
options =   (("A. A programming language","B. An operating system","C. A web browser","D. A database"),
            ("A. show()","B. print()","C. display()","D. write()"),
            ("A. //","B. /* */","C. #","D. --"),
            ("A. name = 'John'","B. variable == name","C. var: name","D. name := variable()"),
            ("A. get()","B. input()","C. read()","D. user_input()"),
            ("A. 4","B. 5","C. 7","D. 8"),
            ("A. int","B. float","C. str","D. bool"),
            ("A. if","B. else","C. elif","D. switch"),
            ("A. for","B. while","C. do-while","D. foreach"),
            ("A. Returns the number of characters in a string.","B. Returns the number of items in a list.","C. Returns the number of keys in a dictionary.","D. Returns the number of lines in a file."))
answers =   ("A","B","C","A","B","B","C","A","A","A")

print("Welcome to my computer quiz game!")
playing = input("Do you want to play?")

if playing != "yes":
    quit()

print("Okay! Let's play :")


guess = []
score = 0
question_num = 0

for question in questions:
    print("-------------------------")
    print(question)
    for option in options[question_num]:
        print(option)
    guess.append(input("Enter (A, B, C, or D): ").upper())
    if guess[question_num] == answers[question_num]:
        score += 1
        print("Correct!")
    else:
        print("Wrong!")
        print(f"{answers[question_num]} is the correct answer.")
    question_num += 1

print(f"\nYour score is: {score}/{len(questions)}")

if score == len(questions):
    print("Excellent! You got all the questions right!")
elif score >= len(questions) / 2:
    print("Good job!")
elif score < len(questions) / 2:
    print ("Better luck next time!")