def modify_content(content):
    """Modify the content before writing to new file (example: uppercase)."""
    return content.upper()


def file_read_write():
    try:
        # Ask user for input file
        input_file = input("Enter the filename to read: ")

        # Try opening the file
        with open(input_file, "r") as f:
            content = f.read()

        # Modify the content
        modified_content = modify_content(content)

        # Create a new output file
        output_file = "modified_" + input_file
        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f"✅ File successfully written to {output_file}")

    except FileNotFoundError:
        print("❌ Error: The file does not exist.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Run program
file_read_write()
