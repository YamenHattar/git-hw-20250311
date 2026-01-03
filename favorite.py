import random

def start_game():
    secret_number = random.randint(1, 100)
    attempts = 0
    
    print("--- Welcome to the Guessing Game! ---")
    print("I am thinking of a number between 1 and 100.")

    while True:
        try:
            user_input = input("Enter your guess: ")
            guess = int(user_input)
            attempts += 1

            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You guessed it in {attempts} tries!")
                break
                
        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    start_game()