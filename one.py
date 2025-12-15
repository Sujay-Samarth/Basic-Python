questions = ("Elements in peroidic table", 
             "Which animal lays big eggs?")

options = (("A.116", "B.117", "C.118", "D.122"),
           ("A. Ostrich", "B. Eagle", "C. Sparrow", "D. Crow"))

answers = ("C", "A")

guesses = []
score = 0
question_number = 0

for question in questions:
    print("-------------")
    print(question)
    for option in options[question_number]:
        print(option)
    
    guess = input("Enter A, B, C, or D: ").upper()
    guesses.append(guess)
    
    if guess == answers[question_number]:
        score += 1
        print("Correct!\n")
    else:
        print("Incorrect. The correct answer was:", answers[question_number], "\n")
    
    question_number += 1
print("------Results-------")
print("Your answers:", end=" ")
for answer in answers:
    print(answer, end=" ")
print("\nYour guesses:", end=" ")
for guess in guesses:
    print(guess, end=" ")
print("\nYour score is:", score, "out of", len(questions)) 
