import random

alphabet = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
cipher = {}
decode_sentence = ""
incorrect_guesses = 0

with open("sentences.txt", "r") as file:
    lines = file.readlines()
    sentence = random.choice(lines)

cipher_type = None
while cipher_type != "1" and cipher_type != "2":
    cipher_type = input("What cipher type do you want?\n1 - Custom\n2 - Automatic\n")

    if cipher_type != "1" and cipher_type != "2":
        print("Please input 1 or 2!")


if cipher_type == "1": # Custom cipher
    for letter in alphabet:
        while letter not in cipher:
            new_letter = input(f"{letter} = ").lower()
            if new_letter not in alphabet:
                print("Please input a single letter from the english alphabet!")
            elif new_letter in (cipher[key] for key in cipher):
                print("That letter has already been used!")
            else:
                cipher[letter] = new_letter
elif cipher_type == "2": # Automatic cipher
    for letter in alphabet:
        while letter not in cipher:
            new_letter = random.choice(alphabet)
            if new_letter not in (cipher[key] for key in cipher):
                cipher[letter] = new_letter

for char in sentence: # Create deode sentence
    if char.isalpha():
        if char.upper() == char: # if char is uppercase
            decode_sentence += cipher[char.lower()].upper() # .lower for alphabet, add as .upper
        else:
            decode_sentence += cipher[char]
    else:
        decode_sentence += char

while decode_sentence != sentence:
    print(f"\nSENTENCE:\n{decode_sentence}")
    guess = input("What is your guess? Format it as letter = guess, or type the entire decoded sentence as your guess!\n")

    if guess == sentence:
        print(f"\nCongrats! You guessed the sentence, and got {incorrect_guesses} guesses wrong.")
        decode_sentence = guess
    elif len(guess) == len(sentence):
        print("Incorrect.")
        incorrect_guesses += 1
    elif len(guess) == 5:
        if guess[0].isalpha() and guess[4].isalpha():
            if cipher[guess[4].lower()] == guess[0].lower():
                print("Correct!")
                for index, letter in enumerate(sentence): # replaceing all instances of guess[4], and not replacing un-ciphered-letters
                    if letter.lower() == guess[4].lower():
                        if decode_sentence[index].isupper():
                            decode_sentence = decode_sentence[:index] + guess[4].upper() + decode_sentence[index+1:]
                        else:
                            decode_sentence = decode_sentence[:index] + guess[4].lower() + decode_sentence[index+1:]
            else:
                print("Incorrect.")
                incorrect_guesses += 1
        else:
            print("You didn't format your guess correctly!\n")
    else:
        print("You didn't format your guess correctly!\n")