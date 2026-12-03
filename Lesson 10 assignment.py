#!/usr/bin/env python3
def get_user_input(prompt):
    # This will obtain a string input from the user and return it.
    return input(prompt)


def search_string(main_string, sub_string):
    # Determines if there is sub string within the main string.
    # Uses the .find() method to locate the starting index.
    # Returns the index if found, otherwise returns -1.
    
    index = main_string.find(sub_string)

    if index != -1:
        print(f"'{sub_string}' was found in the main string at index {index}")
        return index
    else:
        print("The string wasn't found")
        return -1


def replace_string(main_string, sub_string):
    # This will ask the user if they want to replace the sub string with a new string.
    choice = input(f"Do you want to replace '{sub_string}' with something else (y/n)? ")

    if choice == "y":
        new_string = input("Enter the new string to replace it with: ")
        string_update = main_string.replace(sub_string, new_string)
        print(f"The updated sentence is: {string_update}")
        return string_update
    else:
        print("You have opted to not make a replacement.")
        return main_string


def main():
    print("Welcome to the String Replacement Testing Tool!")
    print("This program will be to demonstrate how to search through strings and test out string-finding functions.")
    print("-" * 80)

    # Get the main string and the sub string from the user
    main_string = get_user_input("Enter a string or sentence to search through: ")
    sub_string = get_user_input("Enter a string to search for: ")

    # Search for the sub string within the main string
    index = search_string(main_string, sub_string)

    # If the string was found, offer the replacement section
    if index != -1:
        print("Starting the string replacement section. Pay close attention!")
        print("-" * 80)
        main_string = replace_string(main_string, sub_string)

    print()
    print("Thank you for helping me test this program!")
    print("Completed by, Daniel Brown.")


main()
