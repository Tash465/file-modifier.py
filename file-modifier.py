# This program reads the contents of a file,
# modifies the text, and saves the modified version into a new file.

def read_file(filename):
    """Open a file and read all its contents"""
    # 'r' means we are opening the file in "read mode"
    with open(filename, 'r') as file:
        return file.read()


def write_file(filename, content):
    """Create a new file and write some content into it"""
    # 'w' means we are opening the file in "write mode"
    # This will overwrite the file if it already exists
    with open(filename, 'w') as file:
        file.write(content)


def modify_content(content):
    """Make changes to the file's content"""
    # Example: turn all text into UPPERCASE
    return content.upper()


def main():
    # Ask the user to type the name of the file they want to read
    input_filename = input("Please enter the filename to read: ")

    # Create a new filename where we will save the modified text
    output_filename = "modified_" + input_filename

    try:
        # Step 1: Read the content from the file
        content = read_file(input_filename)

        # Step 2: Modify the content (make it uppercase in this example)
        modified_content = modify_content(content)

        # Step 3: Save the modified content into a new file
        write_file(output_filename, modified_content)

        # Tell the user everything worked fine
        print(f"Modified content has been written to {output_filename}")

    # Handle errors in case something goes wrong
    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' does not exist.")
    except IOError:
        print(f"Error: The file '{input_filename}' could not be read.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# This makes sure the program only runs when we run this file directly
if __name__ == "__main__":
    main()
