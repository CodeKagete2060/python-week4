# ----------------- File Read & Write Challenge -----------------

# This program will:
# 1. Ask the user for a filename to read.
# 2. Try to open the file and read its content.
# 3. Modify the content (for demo, we'll convert text to uppercase).
# 4. Save the modified content to a new file.

def file_read_write():
    # Step 1: Ask the user for the filename to read
    filename = input("Enter the filename to read: ")

    try:
        # Step 2: Try to open the file in read mode
        with open(filename, "r") as file:
            content = file.read()
            print("\n✅ File read successfully!\n")

        # Step 3: Modify the content (convert text to UPPERCASE as an example)
        modified_content = content.upper()

        # Step 4: Write the modified content to a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as new_file:
            new_file.write(modified_content)

        print(f"🎉 Modified content has been written to '{new_filename}'.")

    except FileNotFoundError:
        # Handles case where the file does not exist
        print("❌ Error: The file does not exist. Please check the filename and try again.")

    except PermissionError:
        # Handles case where file exists but can't be accessed (e.g., read-only)
        print("❌ Error: You don’t have permission to read this file.")

    except Exception as e:
        # Handles any other unexpected errors
        print(f"❌ An unexpected error occurred: {e}")


# ----------------- MAIN PROGRAM -----------------

if __name__ == "__main__":
    print("📂 Welcome to the File Read & Write Challenge!")
    file_read_write()
