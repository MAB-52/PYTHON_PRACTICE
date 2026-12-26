# quiz_questions = {
#     1: {
#         "question": "What is the capital of India?",
#         "options": {"A": "Mumbai", "B": "New Delhi", "C": "Kolkata", "D": "Chennai"},
#         "answer": "B",
#     },
#     2: {
#         "question": "Which planet is known as the Red Planet?",
#         "options": {"A": "Venus", "B": "Jupiter", "C": "Mars", "D": "Saturn"},
#         "answer": "C",
#     },
#     3: {
#         "question": "Which keyword is used to define a function in Python?",
#         "options": {"A": "def", "B": "func", "C": "function", "D": "define"},
#         "answer": "A",
#     },
#     4: {
#         "question": "What is 12 x 8?",
#         "options": {"A": "86", "B": "108", "C": "92", "D": "96"},
#         "answer": "D",
#     },
#     5: {
#         "question": "What is the largest ocean on Earth?",
#         "options": {"A": "Atlantic", "B": "Pacific", "C": "Indian", "D": "Arctic"},
#         "answer": "B",
#     },
# }

# money = [1000, 2000, 3000, 4000, 5000]
# final_amount = 0
# correct = 0

# while True:
#     play_game = input("Enter 'Y' to start the game or Enter 'N' to exit the game: ").lower()
#     if(play_game == 'N' or play_game == 'n'):
#         print("Thank you for playing.....")
#         print(f"You won {final_amount} Rs.")
#         break
#     else:
#         for number,question in quiz_questions.items():
#             print(f"{number} : {question['question']}")

#             for letter, options in question['options'].items():
#                 print(f"{letter} . {options}")
 
#             while True:
#                 user_continue = input("Do you want to quit or continue, Enter Yes or No: ").strip().lower()
#                 if user_continue == 'yes':
#                     answer = input("Enter the correct option: ").strip().upper()
#                     if answer == question['answer']:
#                         final_amount = money[correct]
#                         correct += 1
#                         print(f"You won : {final_amount}")
#                         break
#                     else:
#                         print(f"Sorry this was wrong answer , you won: {final_amount}")
#                         break
#                 else:
#                     print(f"You won {final_amount} Rs.")
#                     break




quiz_questions = {
    1: {
        "question": "What is the capital of India?",
        "options": {"A": "Mumbai", "B": "New Delhi", "C": "Kolkata", "D": "Chennai"},
        "answer": "B",
    },
    2: {
        "question": "Which planet is known as the Red Planet?",
        "options": {"A": "Venus", "B": "Jupiter", "C": "Mars", "D": "Saturn"},
        "answer": "C",
    },
    3: {
        "question": "Which keyword is used to define a function in Python?",
        "options": {"A": "def", "B": "func", "C": "function", "D": "define"},
        "answer": "A",
    },
    4: {
        "question": "What is 12 x 8?",
        "options": {"A": "86", "B": "108", "C": "92", "D": "96"},
        "answer": "D",
    },
    5: {
        "question": "What is the largest ocean on Earth?",
        "options": {"A": "Atlantic", "B": "Pacific", "C": "Indian", "D": "Arctic"},
        "answer": "B",
    },
}

money = [1000, 2000, 3000, 4000, 5000]
final_amount = 0

while True:
    play_game = input("Enter 'Y' to start the game or Enter 'N' to exit the game: ").strip().lower()

    if play_game == 'n':
        print("Thank you for playing.....")
        print(f"You won {final_amount} Rs.")
        break
    elif play_game != 'y':
        print("Please enter Y or N.")
        continue

    # reset for a new game
    final_amount = 0
    correct = 0

    for number, question in quiz_questions.items():
        print(f"\n{number} : {question['question']}")

        for letter, option in question['options'].items():
            print(f"{letter} . {option}")

        # ask whether to continue
        while True:
            user_continue = input("Do you want to continue? Enter Yes or No: ").strip().lower()
            if user_continue in ('yes', 'no'):
                break

        if user_continue == 'no':
            break  # leave the game

        # get a valid option
        while True:
            answer = input("Enter the correct option: ").strip().upper()
            if answer in question['options']:
                break
            print("Please enter A, B, C or D.")

        if answer == question['answer']:
            final_amount = money[correct]
            correct += 1
            print(f"Correct! You won : {final_amount}")
        else:
            print(f"Sorry, wrong answer. Your amount is still {final_amount}")

    print(f"\nGame over. You won {final_amount} Rs.")