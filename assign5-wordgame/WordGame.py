
'''
Created on December 17th, 2026

Sofia Tellez-Nunez
'''

import random

ALPHABET = "abcdefghijklmnopqrstuvwxyz"
MAX_WRONG = 6


def getUserInputInteger():
    '''
    Asks users to input a whole number greater than or equal to 0.
    If the input is not valid, it should loop.
    '''

    while True:
        userInput = input("Enter a whole #: ").strip()

        if userInput.isdigit():
            return int(userInput)

        print("# must be a whole number, 0 or greater")


def readFileAndFilterWords(filename, criteria, length):
    '''
    Reads the lowerwords.txt file and returns a list of strings
    that fit the criteria defined by 'criteria' and 'length'.

    criteria:
    1: shorter than or equal to length
    2:exactly length
    3: longer than or equal to length
    '''

    words = []

    with open(filename, "r") as f:
        for line in f:
            word = line.strip().lower()

            if word.isalpha() and MoreFilter(word, criteria, length):
                words.append(word)

    return words


def MoreFilter(word, criteria, length):
    '''
    Checks if the word length fits the desired criteria.
    '''

    if criteria == 1:
        return len(word) <= length

    elif criteria == 2:
        return len(word) == length

    elif criteria == 3:
        return len(word) >= length

    else:
        return False


def getString(stringList):
    '''
    Returns a randomly chosen string from stringList.
    '''

    return random.choice(stringList)


def getGameDisplay(gameStatusAsList):
    '''
    Returns a string displaying the player's current game status.
    Each item is displayed on its own line.
    '''

    lines = ["Game Status"]

    for item in gameStatusAsList:
        lines.append("- " + item)

    return "\n".join(lines)


def getUserInputString(bannedList, allowedList):
    '''
    Asks the user for a string and keeps asking until it is acceptable.

    Reprompts if the input has no letters, contains more than one character, has already been guessed, is not in the allowed list
    '''

    while True:
        text = input("Enter your guess here: ").strip().lower()

        if len(text) != 1 or not text.isalpha():
            print("Please enter one letter at a time")

        elif text in bannedList:
            print("You already guessed that! Try again")

        elif text in allowedList:
            return text

        else:
            print("Please enter a valid letter")


def stone_counter(wrongCount, total=MAX_WRONG):
    '''
    Returns the stone row as a string:
    X = stone taken (wrong)
    0 = stone still safe.

    Example: stone_counter(3) returns "X X X 0 0 0".
    '''

    return " ".join(
        "X" if i < wrongCount else "0"
        for i in range(total)
    )


def word_tracker(word, guessed):
    '''
    Returns the hidden word with unguessed letters shown as underscores.
    Example: "_ o _ _".
    '''

    return " ".join(
        c if c in guessed else "_"
        for c in word
    )


def isWon(word, guessed):
    '''
    Returns True if every letter in the word has been guessed.
    '''

    return all(c in guessed for c in word)


def runGame(filename, randomSeed):
    '''
    This is the main game function.

    Returns a boolean representing whether the user has won.
    '''

    random.seed(randomSeed)

    print("Welcome to Marvel Hangman!")
    print("Guess the word one letter at a time")
    print("You have 6 Infinity stones to protect: 0 0 0 0 0 0")
    print("Thanos steals a stone (X) after each wrong letter you guess")
    print("Avengers, assemble!")

    length = 0

    while length < 4 or length > 7:
        print("How many letters in desired word (4 to 7)?")
        length = getUserInputInteger()

        if length < 4 or length > 7:
            print("Please choose a number between 4 and 7")

    words = readFileAndFilterWords(filename, 2, length)

    if len(words) == 0:
        print("No words found")
        return False

    secret = getString(words)

    guessed = []
    wrong = 0

    while wrong < MAX_WRONG and not isWon(secret, guessed):

        wrongLetters = [
            c for c in guessed if c not in secret
        ]

        if len(wrongLetters) == 0:
            wrongText = "(none)"
        else:
            wrongText = ", ".join(wrongLetters)

        status = [
            "Word: " + word_tracker(secret, guessed),
            "Wrong: " + wrongText,
            "Stones: " + stone_counter(wrong)
        ]

        print()
        print(getGameDisplay(status))

        letter = getUserInputString(guessed, list(ALPHABET))

        guessed.append(letter)

        if letter not in secret:
            wrong += 1
            print("Thanos takes a stone!")
        else:
            print("Nice hit!")

    print()

    if isWon(secret, guessed):
        print("Word: " + word_tracker(secret, guessed))
        print("AVENGERS, ASSEMBLE! You win!")
        return True

    print("Stones: " + stone_counter(wrong))
    print("Snap! The word was '" + secret + "'.")
    return False


if __name__ == "__main__":

    randomSeed = 0  # update random seed here

    runGame("lowerwords.txt", randomSeed)

