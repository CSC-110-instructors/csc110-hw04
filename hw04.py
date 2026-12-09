# ------------------------------------------------------
#        Name: Brook Koester
#       Peers: (add any collaborators)
#  References: (anything you checked to solve this)
# ------------------------------------------------------
import sys

secret_word = "food"

# Task 1
def check_text():
     while True:
        sentence = input("Give me a sentence: ")
        # lower() makes the check case-insensitive, so "food" and "Food" both match
        if "food" in sentence.lower():
            print('You used the word "food" or the word "Food"!')
            break  # found it
        print("Try again")

    """ Add your docstring """
    pass



# Task 2
def check_greater():
     while True:
        first = int(input("Give me a first integer: "))
        second = int(input("Give me a second integer: "))
        if first == second:
            print("Try again")  # equal numbers aren't allowed
        elif second > first:
            print("Second is Greater")
            break
        else:
            print("First is Greater")
            break

    """ Add your docstring """
    pass



# Task 3
def get_special_numbers():
     """Print the numbers 3, 9, 21, 27, 33, 39 (odd multiples of 3 up to 40, skipping 15)."""
    # Start at 3 and step by 6, which gives 3, 9, 15, 21, 27, 33, 39
    for num in range(3, 40, 6):
        if num == 15:
            continue  # skip 15 to match the expected output
        print(num)

    """ Add your docstring """
    pass


# Task 4.a
def my_for_loop():
    """ Add your docstring """
    text = input("Give me a string: ")
    for letter in text:  # a for loop visits one character at a time
        if letter.lower() in "aeiou":
            print(f"letter {letter} is a vowel")
        else:
            print(f"letter {letter} is a consonant")
    pass

# Task 4.b
def my_while_loop():
     while True:
        choice = input("Choose one option: a, b, or c: ")
        if choice == "b":
            print("Goodbye")
            break  # 'b' ends the loop
        elif choice == "a" or choice == "c":
            continue  # valid option, ask again
        else:
            print("try again")# anything else is invalid
    """ Add your docstring """
    pass

# ---------------------------------------
# Do not modify anything below this line
# ---------------------------------------

def main():

    # Task 1 calls
    check_text()

    # Task 2 calls
    check_greater()

    # Task 3 calls
    get_special_numbers()

    # Task 4 calls
    my_for_loop()
    my_while_loop()

if __name__ == "__main__":
    main()
    print("The End")
