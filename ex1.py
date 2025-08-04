
def play_game(hword) :


    user_guess = ""
    hidden_word = hword
    number_of_guesses = 0

    print("Welcome to the Word Guessing Game!")
    print("What is your guess?")


    while number_of_guesses < 6 :
        number_of_guesses += 1
        user_guess = input("Enter your guess: ")
        print(user_guess)

        if user_guess == hidden_word:
            print("Congratulations! You guessed the word correctly!")
            break
        else :
### for letter in user_guess:
            for index in range(len(user_guess)):
                #print(user_guess[index], "is at index", index)
                if user_guess[index] == hidden_word[index]:
                    print("Letter", user_guess[index], "is at the same index", index)
                elif user_guess[index] in hidden_word:
                    print("Letter", user_guess[index], "is in the word but at a different index")   
                else :
                    print("Letter", user_guess[index], "is not in the word")

    if number_of_guesses == 6:
            print("Sorry, you've used all your guesses. The word was:", hidden_word)
    else :
        print("You guessed the word in", number_of_guesses, "guesses!")





   # if letter in hidden_word and 
    #    print(letter, "is in the word")
    #else:
    #    print(letter, "is not in the word")


play_game("clear")
play_game("robot")