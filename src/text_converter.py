def text_to_binary():
    """
    Converts a string of text into its binary representation.
    """
    print("--- Text to Binary Converter ---")
    
    # Get input text from the user.
    input_text = input("Enter the text you want to convert:\n")
    
    # Use a list comprehension to perform the conversion.
    # For each character in the input string:
    # 1. ord(char) gets the integer ASCII value of the character.
    # 2. format(..., '08b') converts that integer to a binary string,
    #    padded with leading zeros to ensure it's always 8 bits long.
    binary_list = [format(ord(char), '08b') for char in input_text]
    
    # Join the list of binary strings with a space for readability.
    binary_result = " ".join(binary_list)
    
    print("\nBinary Result:")
    print(binary_result)

# --- Run the Program ---
if __name__ == "__main__":
    text_to_binary()
