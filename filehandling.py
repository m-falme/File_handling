def file_read_write():
    try:
        # Read content from input file
        with open("input.txt", "r") as infile:
            content = infile.read()

        # Modify the content
        modified_content = content.upper()

        # Write modified content to a new file
        with open("output.txt", "w") as outfile:
            outfile.write(modified_content)

        print("File has been read and modified content written to output.txt")

    except FileNotFoundError:
        print("Error: input.txt file not found. Please create the file first.")


# Error Handling 
def safe_file_reader():
    try:
        # Ask user for a filename
        filename = input("Enter the filename to read:")

        with open(filename, "r") as f:
            print("\nFile Content")
            print(f.read())

    except FileNotFoundError:
        print("Error: The file does not exist.")
    except PermissionError:
        print("Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"Unexpected error: {e}")


# Main Program
if __name__ == "__main__":
    print("Running File Read & Write Challenge")
    file_read_write()
    print("\nRunning Error Handling Lab.")
    safe_file_reader()
