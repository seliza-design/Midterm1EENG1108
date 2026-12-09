# hangman.py
# Name: Sarah Elleman
# Collaborators: N/A
# Time spent:

# Hangman Game
# Helper code
import random
import string

WORDLIST_FILENAME = "words.txt"


def load_words():
    """
    Returns a list of valid words. Words are strings of lowercase letters.
    
    Depending on the size of the word list, this function may
    take a while to finish.
    """
    print("Loading word list from file...")
    # inFile: file
    inFile = open(WORDLIST_FILENAME, 'r')
    # line: string
    line = inFile.readline()
    # wordlist: list of strings
    wordlist = line.split()
    print("  ", len(wordlist), "words loaded.")
    return wordlist



def choose_word(wordlist):
    """
    wordlist (list): list of words (strings)
    
    Returns a word from wordlist at random
    """
    return random.choice(wordlist)

# end of helper code
# Load the list of words into the variable wordlist
# so that it can be accessed from anywhere in the program
wordlist = load_words()


def is_word_guessed(secret_word, letters_guessed):
    for letter in secret_word:
        if letter not in letters_guessed:
            return False
    return True


def get_guessed_word(secret_word, letters_guessed):
    result = ""
    for letter in secret_word:
        if letter in letters_guessed:
            result += letter
        else: result += "_ "
    return result

def get_available_letters(letters_guessed):
    available_letters = ""
    for letter in string.ascii_lowercase:
        if letter not in letters_guessed:
            available_letters += letter
    return available_letters
    

def hangman(secret_word):

    guesses_left = 6
    warnings = 3
    letters_guessed = []

    print("Thinking of a word that is", len(secret_word), "letters long.")

    while not is_word_guessed(secret_word, letters_guessed) and guesses_left > 0:

        print("You have", guesses_left, "guesses left.")
        print("Available letters:", get_available_letters(letters_guessed))

        guess = input("Please guess a letter: ").lower()

        # Invalid input
        if not guess.isalpha():
            print("Oops! That is not a valid letter.")

            if warnings > 0:
                warnings -= 1
                print("You have", warnings, "warnings left.")
            else:
                guesses_left -= 1
                print("You have lost a guess.")

        # Letter was already guessed
        elif guess in letters_guessed:
            print("Oops! You've already guessed that letter.")

            if warnings > 0:
                warnings -= 1
                print("You now have", warnings, "warnings left.")
            else:
                guesses_left -= 1
                print("You have lost a guess.")

        # New letter
        else:
            letters_guessed.append(guess)

            # Correct guess
            if guess in secret_word:
                print("Good guess:", get_guessed_word(secret_word, letters_guessed))

            # Incorrect vowel
            elif guess in "aeiou":
                guesses_left -= 2
                print("Oops! That letter is not in my word:",
                      get_guessed_word(secret_word, letters_guessed))

            # Incorrect consonant
            else:
                guesses_left -= 1
                print("Oops! That letter is not in my word:",
                      get_guessed_word(secret_word, letters_guessed))

        print("------------")

    # Player ran out of guesses
    if guesses_left == 0:
        print("You ran out of guesses. The word was", secret_word)

    # Player guessed the word
    else:
        print("Congratulations, you won!")
        score = guesses_left * len(set(secret_word))
        print("Your score for this game is", score)



# When you've completed your hangman function, scroll down to the bottom
# of the file and uncomment the first two lines to test
#(hint: you might want to pick your own
# secret_word while you're doing your own testing)


# -----------------------------------


def match_with_gaps(my_word, other_word):
    my_word = my_word.replace(" ", "")

    if len(my_word) != len(other_word):
        return False

    revealed_letters = ""

    for letter in my_word:
        if letter != "_":
            revealed_letters += letter

    for i in range(len(my_word)):
        if my_word[i] != "_" and my_word[i] != other_word[i]:
            return False

        if my_word[i] == "_" and other_word[i] in revealed_letters:
            return False

    return True



def show_possible_matches(my_word):
    found_match = False

    for word in wordlist:
        if match_with_gaps(my_word, word):
            print(word,end=" ")
            found_match = True
    if not found_match:
        print("no matches found")



def hangman_with_hints(secret_word):

    guesses_left = 6
    warnings = 3
    letters_guessed = []

    print("Thinking of a word that is", len(secret_word), "letters long.")

    while not is_word_guessed(secret_word, letters_guessed) and guesses_left > 0:

        print("You have", guesses_left, "guesses left.")
        print("Available letters:", get_available_letters(letters_guessed))

        guess = input("Please guess a letter: ").lower()

        # Hint
        if guess == "*":
            show_possible_matches(get_guessed_word(secret_word, letters_guessed))

        # Invalid input
        elif not guess.isalpha():
            print("Oops! That is not a valid letter.")

            if warnings > 0:
                warnings -= 1
                print("You have", warnings, "warnings left.")
            else:
                guesses_left -= 1
                print("You have lost a guess.")

        # Letter was already guessed
        elif guess in letters_guessed:
            print("Oops! You've already guessed that letter.")

            if warnings > 0:
                warnings -= 1
                print("You now have", warnings, "warnings left.")
            else:
                guesses_left -= 1
                print("You have lost a guess.")

        # New letter
        else:
            letters_guessed.append(guess)

            # Correct guess
            if guess in secret_word:
                print("Good guess:",
                      get_guessed_word(secret_word, letters_guessed))

            # Incorrect vowel
            elif guess in "aeiou":
                guesses_left -= 2
                print("Oops! That letter is not in my word:",
                      get_guessed_word(secret_word, letters_guessed))

            # Incorrect consonant
            else:
                guesses_left -= 1
                print("Oops! That letter is not in my word:",
                      get_guessed_word(secret_word, letters_guessed))

        print("------------")

    # Game over
    if guesses_left == 0:
        print("You ran out of guesses. The word was", secret_word)

    else:
        print("Congratulations, you won!")
        score = guesses_left * len(set(secret_word))
        print("Your score for this game is", score)

# When you've completed your hangman_with_hint function, comment the two similar
# lines above that were used to run the hangman function, and then uncomment
# these two lines and run this file to test!
# Hint: You might want to pick your own secret_word while you're testing.


if __name__ == "__main__":
    # pass

    # To test part 2, comment out the pass line above and
    # uncomment the following two lines.
    
    #secret_word = choose_word(wordlist)
    #hangman(secret_word)

###############
    
    # To test part 3 re-comment out the above lines and 
    # uncomment the following two lines. 
    
    secret_word = choose_word(wordlist)
    hangman_with_hints(secret_word)
