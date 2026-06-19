# Name: JESSE ALMARKER
# Student ID: S201422127
# Date: 05/06/2026
# Purpose:
# "To use string manipulation for Python Primary School and provide them with a
# Chis-Words application for converting English words using the specified rules.

print("Choose input file: 1, 2, or 3")
choice = input("Enter number: ")

if choice == "1":
    filename = "input1.txt"
elif choice == "2":
    filename = "input2.txt"
elif choice == "3":
    filename = "input3.txt"
else:
    filename = "input.txt"

# (This allows for selection of each input file for testing.)

input_file = open(filename, "r")
words = input_file.read().split()
input_file.close()

vowels = ['a','e','i','o','u']

# (This is a list of vowels for iteration and specified process through the applicaiton.)

chis_words = []

for word in words:
    lower_word = word.lower()
    first_vowel_index = -1

    for i in range(len(lower_word)):
        if lower_word[i] in vowels:
            first_vowel_index = i
            break

    if first_vowel_index == 0:

        new_word = word + "way"

    elif first_vowel_index == -1:

        new_word = word + "ay"

    else:

        start = word[first_vowel_index:]
        end = word[:first_vowel_index]
        new_word = start + end + "ay"

    chis_words.append(new_word)

# (This is the main loop: it converts each English word into Chis-Words using the rules.)

output_file = open("output.txt", "w")
for cw in chis_words:
    output_file.write(cw + "\n")
output_file.close()

# (This creates an output file for the conversion of language.)
