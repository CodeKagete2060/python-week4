print("📂 Welcome to the File Read & Write Challenge!")

filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as file:
        content = file.read()
        print("\n✅ File read successfully!\n")

    modified_content = content.upper()

    new_filename = "modified_" + filename
    with open(new_filename, "w") as new_file:
        new_file.write(modified_content)

    print(f"🎉 Modified content has been written to '{new_filename}'.")

except FileNotFoundError:
    print("❌ Error: The file does not exist. Please check the filename and try again.")
except PermissionError:
    print("❌ Error: You don’t have permission to read this file.")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")
