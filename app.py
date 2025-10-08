import random

def generate_words(length):
    words = []
    randomised_wordlist = []
    j = 0
    with open('words.txt', 'r') as f:
        for i in f:
            j += 1
            words.append(i.strip())

        for i in range(length):
            randomised_wordlist.append(words[random.randint(0,j-1)])

        randomised_words = ' '.join(randomised_wordlist)
    
    return randomised_words



def check_input(length):
    try:
        length = int(length)
    except:
        raise ValueError("Length must be a number with a minimum of 1")
    
    if length < 1:
        print("Length too small. Setting length as 1.")
        length = 1

    if length > 10000000:
        input("WARNING: This is very large. Click [Enter] to continue.")

    return length


print("Welcome! We're about to generate a bank of completely randomised words.")
length = input('How many words do you want? ')
length = check_input(length)

with open('generated_words.txt', 'w') as file:
    file.writelines(generate_words(length))

print("Successfully generated! Check the new generated_words.txt file.") 