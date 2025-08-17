def binary_to_text():
    """
    Converts a string of binary code back into text.
    """
    print("--- Binary to Text Converter ---")
    
    # Get the binary string from the user.
    binary_input = input("Enter the binary code (separated by spaces):\n")
    
    # Split the input string by spaces to get a list of individual binary codes.
    binary_values = binary_input.split()
    
    text_result = ""
    try:
        # Loop through each binary value in the list.
        for binary_value in binary_values:
            # Convert the binary string to an integer (base 2).
            an_integer = int(binary_value, 2)
            
            # Convert the integer (ASCII value) back to a character.
            ascii_character = chr(an_integer)
            
            # Add the character to our result string.
            text_result += ascii_character
            
        print("\nText Result:")
        print(text_result)
        
    except ValueError:
        # Handle cases where the input is not a valid binary string.
        print(f"\nError: Invalid binary value found in your input.")
    except TypeError:
        print("\nError: An unexpected issue occurred during conversion.")


# --- Run the Program ---
if __name__ == "__main__":
    binary_to_text()
