guess = input("Enter an alphabet: ").upper()

attempts = attempts + 1

if len(guess) != 1 or not guess.isalpha():
    print("Please enter only one alphabet.")
    attempts = attempts - 1

elif guess < secret_letter:
    print("Your alphabet comes before the secret alphabet.")

elif guess > secret_letter:
    print("Your alphabet comes after the secret alphabet.")

else:
    print("Congratulations! You guessed the correct alphabet.")
    print("The correct alphabet is:", secret_letter)
    print("Number of attempts:", attempts)
    break
