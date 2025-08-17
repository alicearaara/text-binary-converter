# Text & Binary Converter Scripts

A collection of two simple, command-line Python scripts for converting text to its binary representation and vice-versa.

## Features

* **Text to Binary:** Converts any standard text string into a sequence of 8-bit binary codes.
* **Binary to Text:** Converts a space-separated string of binary codes back into readable text.
* **User-Friendly:** Both scripts provide clear prompts for input.
* **Error Handling:** The binary-to-text script includes basic validation to catch non-binary input.

---

### 1. Text to Binary Converter (`text_to_binary.py`)

This script takes a sentence or phrase and converts each character into its corresponding 8-bit ASCII binary code, separated by spaces for readability.

**Example:**
* **Input:** `Hi`
* **Output:** `01001000 01101001`

### 2. Binary to Text Converter (`binary_to_text.py`)

This script performs the reverse operation. It takes a string of space-separated binary codes and converts them back into their original text characters.

**Example:**
* **Input:** `01001000 01101001`
* **Output:** `Hi`

---

## How to Use

1.  **Run from Terminal:** Open a terminal or command prompt, navigate to the directory where you saved the files, and run the desired script using the `python` command:

    ```bash
    # To run the text-to-binary converter
    python3 src/text_to_binary.py
    ```
    *or*
    ```bash
    # To run the binary-to-text converter
    python3 src/binary_to_text.py
    ```

2.  **Follow the Prompts:** Enter the text or binary code when prompted, and the script will display the converted result.