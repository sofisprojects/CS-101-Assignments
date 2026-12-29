'''
Created on December 17th, 2026

Sofia Tellez-Nunez
'''

import random

ALPHABET = "abcdefghijklmnopqrstuvwxyz"
MAX_WRONG = 6

MARVEL = {
    "thor": "hero", "wasp": "hero", "storm": "hero", "rogue": "hero",
    "beast": "hero", "blade": "hero", "groot": "hero", "vision": "hero",
    "falcon": "hero", "gambit": "hero", "rocket": "hero", "mantis": "hero",
    "panther": "hero", "strange": "hero", "cyclops": "hero",
    "loki": "Asgardian", "odin": "Asgardian", "frigga": "Asgardian",
    "doom": "villain", "ares": "villain", "zeus": "villain",
    "venom": "villain", "rhino": "villain", "hydra": "villain",
    "goblin": "villain", "lizard": "villain", "nebula": "villain",
    "carnage": "villain", "electro": "villain", "vulture": "villain",
    "sandman": "villain", "kingpin": "villain", "magneto": "villain",
    "stark": "last name", "rogers": "last name", "parker": "last name",
    "banner": "last name", "barton": "last name", "barnes": "last name",
    "wilson": "last name", "lang": "last name", "quill": "last name",
    "osborn": "last name", "grey": "last name", "spector": "last name",
    "jones": "last name", "castle": "last name", "fisk": "last name",
    "stacy": "last name", "wong": "last name", "xavier": "last name",
    "peter": "first name", "steve": "first name", "bruce": "first name",
    "clint": "first name", "scott": "first name", "carol": "first name",
    "hope": "first name", "stephen": "first name", "matt": "first name",
    "wade": "first name", "logan": "first name", "marc": "first name",
    "jessica": "first name", "luke": "first name", "jane": "first name",
    "gwen": "first name", "harry": "first name", "norman": "first name",
    "kurt": "first name", "jean": "first name", "reed": "first name",
    "nick": "first name", "bucky": "first name",
    "marvel": "item or idea", "avenger": "item or idea",
    "shield": "item or idea", "hero": "item or idea",
    "power": "item or idea", "snap": "item or idea",
    "stone": "item or idea", "cape": "item or idea",
    "mask": "item or idea", "suit": "item or idea",
    "tower": "item or idea", "gamma": "item or idea",
    "serum": "item or idea", "hammer": "item or idea",
    "cosmic": "item or idea", "skull": "item or idea",
    "mind": "item or idea", "soul": "item or idea",
    "time": "item or idea", "space": "item or idea",
    "swing": "item or idea", "mutant": "item or idea",
    "villain": "item or idea", "eternal": "item or idea",
    "sanctum": "item or idea",
}


def getUserInputInteger():
    '''
    Asks users to input an integer and check if the inputted
    integer follows this rule of being greater than 0. If not, it should loop
    '''
    while True:
        userInput = input("Enter a whole #: ").strip()
        if userInput.isdigit():
            return int(userInput)
        print("# must be a whole number, 0 or greater")


def readFileAndFilterWords(filename, criteria, length):
    '''
   Reads the lowerwords.txt file and returns a list of strings that
    fit the criteria defined by 'criteria' and 'length'.

    filename: string
    criteria: integer that is 1, 2, or 3
    length: minimum or maximum length of the word to be returned

    You should decide what is the logical combination of 'criteria'
    and 'length' to fit the procedures needed for your specific game.

    Like many functions in this assignment, there is no one correct
    way to implement a function
    '''

    words = []
    with open(filename) as f:
        for line in f:
            word = line.strip()
            if MoreFilter(word, criteria, length):
                words.append(word)
    return words


def MoreFilter(word, criteria, length):
    "This filter checks if length fits desired criteria"
    if criteria == 1:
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
    Returns  randomly chosen string from 'stringList'.

    stringList: list of strings/words
    '''

    return random.choice(stringList)


def getGameDisplay(gameStatusAsList):
    '''
    Returns a string that displays the player's current
    status in the game using the strings in 'gameStatusAsList'.
    It adds a title and puts each item on its own line, so the
    result is longer than the items combined.

    gameStatusAsList: list of strings
    '''

    lines = ["Game Status"]
    for item in gameStatusAsList:
        lines.append("- " + item)
    return "\n".join(lines)


def getUserInputString(bannedList, allowedList):
    '''
    Asks the user for a string and keeps asking until it is acceptable.
    Reprompts if the input has no letters or is in bannedList. Returns
    the input if it is in allowedList. If allowedList is empty, any
    input with a letter that is not banned is accepted, so the loop
    can never run forever.

    bannedList: list of strings
    allowedList: list of strings
    '''
    while True:
        text = input("Enter your guess here: ").strip().lower()
        if not any(c.isalpha() for c in text):
            print("Please enter an input with at least one letter")
        elif text in bannedList:
            print("You already guessed that. Try another character")
        elif text in allowedList:
            return text
        elif len(allowedList) == 0:
            return text
        else:
            print("Please enter a valid input")


def stone_counter(wrongCount, total=MAX_WRONG):
    '''
    Returns the stone row as a string: X = stone taken (wrong guess),
    0 = stone still safe. Example: stone_counter(3) is "X X X 0 0 0".
    '''
    return " ".join("X" if i < wrongCount else "0" for i in range(total))


def word_tracker(word, guessed):
    '''
    Returns the hidden word with unguessed letters shown as
    underscores. Example: "_ o _ _".
    '''
    return " ".join(c if c in guessed else "_" for c in word)


def useMarvelWords(words):
    '''
    Returns only the words from the list that are in the MARVEL set.
    '''
    return [w for w in words if w in MARVEL]


def getHint(word, mode):
    '''
    Returns a hint for the word: its Marvel category in mode 1,
    or its length in mode 0.
    '''
    if mode == 1:
        return "Marvel " + MARVEL.get(word, "word")
    return str(len(word)) + "-letter word"


def isWon(word, guessed):
    '''
    Returns True if every letter in word has been guessed.
    '''
    return all(c in guessed for c in word)


def runGame(filename, randomSeed):
    '''
    This is the main game function.

    Returns a boolean value representing whether the user
    has won the game or not

    filename: string, referring to lowerwords.txt
    randomSeed: integer, setting a random state
    '''

    random.seed(randomSeed)
    print("Welcome to Marvel Hangman!")
    print("Guess the word one letter at a time")
    print("You have 6 Infinity stones to protect: 0 0 0 0 0 0")
    print("Thanos steals a stone (X) after each wrong letter you guess")
    print("Avengers, assemble!")

    mode = -1
    while mode != 0 and mode != 1:
        print("Mode: 0 = All Words, 1 = Marvel Terms")
        mode = getUserInputInteger()

    length = 0
    while length < 4 or length > 7:
        print("How many letters in desired word (4 to 7)?")
        length = getUserInputInteger()

    words = readFileAndFilterWords(filename, 2, length)
    if mode == 1:
        words = use(words)
    if len(words) == 0:
        print("No words found")
        return False

    secret = getString(words)
    guessed = []
    wrong = 0

    while wrong < MAX_WRONG and not isWon(secret, guessed):
        wrongLetters = [c for c in guessed if c not in secret]
        if len(wrongLetters) == 0:
            wrongText = "(none)"
        else:
            wrongText = ", ".join(wrongLetters)
        status = ["Hint: " + getHint(secret, mode),
                  "Word: " + word_tracker(secret, guessed),
                  "Wrong: " + wrongText,
                  "Stones: " + stone_counter(wrong)]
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
