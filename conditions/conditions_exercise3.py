'''
Third exercise is for:
Guess the correct number!
 '''
Guessed = int(input("Please enter a number:\n"))
correct_number = 7
if Guessed == correct_number:
    print("Good guess.")
else:
    print(f"You guessed {Guessed} , but the correct number is {correct_number}!")