#!/usr/bin/env python3

import csv
import os
# Import os is used, as found, in order to check the path of the existing file before opening, otherwise the program would crash.

FILE_NAME = "contacts.csv"
NAME_INDEX = 0
PHONE_INDEX = 1
EMAIL_INDEX = 2


def create_csv_file():
    # Create a new CSV file with appropriate rows.
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Phone", "Email"])
    print("The Contacts file was created!")


def add_contact():
    # Get contact info from the user and append it to the CSV file.
    name = input("Enter the contact's name: ")
    phone = input("Enter the contact's phone number: ")
    email = input("Enter the contact's email: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, phone, email])

    print("A new contact was added.")


def display_contacts(contacts):
    # Display a list of contacts in like a table. Trying to practice formatting..
    print("\nContact Information")
    print("-" * 10)
    print(f"{'Name':<20}{'Phone':<15}{'Email':<25}")
    print("-" * 60)
    for contact in contacts:
        print(f"{contact[NAME_INDEX]:<20}{contact[PHONE_INDEX]:<15}{contact[EMAIL_INDEX]:<25}")


def view_contacts():
    # Read all contacts from the file and display it for the user.
    if not os.path.exists(FILE_NAME):
        print("No Contacts file exists yet. Please create one first.")
        return

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        rows = list(reader)

    # Skip the header row (first row) and keep only the contacts
    contacts = rows[1:]

    if not contacts:
        print("There are no contacts to display.")
    else:
        display_contacts(contacts)


def edit_contact():
    # Edit an existing contact's phone and email.
    if not os.path.exists(FILE_NAME):
        print("No Contacts file exists yet. Please create one first!")
        return

    # Read the CSV file and save the results into a list
    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        rows = list(reader)

    # Separate the header from the contacts
    header = rows[0]
    contacts = rows[1:]

    if not contacts:
        print("The contacts list is empty.")
        return

    # Show the list of existing contacts
    print("\nExisting Contacts:")
    display_contacts(contacts)

    # Ask the user which contact to edit
    search_name = input("\nWhich contact would you like to edit? Enter the name: ").strip()

    selected = None
    for contact in contacts:
        if contact[NAME_INDEX].lower() == search_name.lower():
            selected = contact
            break

    if selected is None:
        print("There is no existing contact with that name.")
        return

    # Show the selected contact's info and ask for confirmation
    print("Is this the one you wish to edit?")
    print(f"Name: {selected[NAME_INDEX]} | Phone: {selected[PHONE_INDEX]} | Email: {selected[EMAIL_INDEX]}")
    confirm = input("Enter y to confirm or n to cancel: ").strip().lower()

    if confirm != "y":
        print("Edit cancelled.")
        return

    # Edit phone (blank input skips)
    new_phone = input("Enter a new phone number (leave blank to skip): ").strip()
    if new_phone != "":
        selected[PHONE_INDEX] = new_phone

    # Edit email (blank input skips)
    new_email = input("Enter a new email (leave blank to skip): ").strip()
    if new_email != "":
        selected[EMAIL_INDEX] = new_email

    # Write all changes back to the CSV file
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(contacts)

    print("The contact was updated successfully.")


def main():
    print("Welcome to the Contact Manager Program!")
    print("-" * 10)
    print()

    while True:
        print("1 - Create a new Contact file")
        print("2 - Add a new contact")
        print("3 - View all contacts")
        print("4 - Edit an existing contact")
        print("5 - Exit the program")

        choice = input("Key in the option of what you want to do: ").strip()

        if choice == "1":
            create_csv_file()
        elif choice == "2":
            add_contact()
        elif choice == "3":
            view_contacts()
        elif choice == "4":
            edit_contact()
        elif choice == "5":
            print("Closing program. See you next time. - Completed by Daniel Brown.")
            break
        else:
            print("Invalid. Please choose an option from the list.")


main()
