"""
Caesar Cipher Tool

A beginner-friendly terminal program that can encrypt and decrypt text
using the Caesar Cipher technique.
"""


def shift_character(character, shift):
    """
    Shift a single alphabetic character by the given amount.

    Uppercase and lowercase letters are preserved.
    Non-alphabetic characters are returned unchanged.
    """
    # Leave spaces, numbers, and symbols unchanged.
    if not character.isalpha():
        return character

    # Decide the ASCII starting point based on letter case.
    if character.isupper():
        base = ord("A")
    else:
        base = ord("a")

    # Convert the letter to a 0-25 index, apply the shift,
    # then convert it back to a character.
    shifted_position = (ord(character) - base + shift) % 26
    return chr(base + shifted_position)


def encrypt_message(message, shift):
    """
    Encrypt a full message using theq
     Caesar Cipher.
    """
    encrypted_text = ""

    # Process each character one at a time.
    for character in message:
        encrypted_text += shift_character(character, shift)

    return encrypted_text


def decrypt_message(message, shift):
    """
    Decrypt a full message by shifting in the opposite direction.
    """
    return encrypt_message(message, -shift)


def get_valid_shift():
    """
    Ask the user for a shift value until a valid integer is entered.
    """
    while True:
        shift_input = input("Enter shift value (integer): ").strip()

        try:
            return int(shift_input)
        except ValueError:
            print("Invalid input. Please enter a whole number like 3, -2, or 10.")


def get_menu_choice():
    """
    Display the menu and return a valid user choice.
    """
    while True:
        print("\nChoose an option:")
        print("  e - Encrypt a message")
        print("  d - Decrypt a message")
        print("  q - Quit")

        choice = input("Enter your choice: ").strip().lower()

        if choice in ("e", "d", "q"):
            return choice

        print("Invalid choice. Please enter 'e', 'd', or 'q'.")


def run_caesar_cipher():
    """
    Main loop for the Caesar Cipher tool.
    Keeps running until the user chooses to quit.
    """
    print("=" * 45)
    print("        Welcome to the Caesar Cipher Tool")
    print("=" * 45)

    while True:
        choice = get_menu_choice()

        if choice == "q":
            print("Goodbye!")
            break

        message = input("Enter your message: ")
        shift = get_valid_shift()

        if choice == "e":
            result = encrypt_message(message, shift)
            print(f"Encrypted message: {result}")
        else:
            result = decrypt_message(message, shift)
            print(f"Decrypted message: {result}")


if __name__ == "__main__":
    run_caesar_cipher()
