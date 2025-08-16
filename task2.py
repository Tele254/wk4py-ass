def read_file_with_error_handling():
    filename = input("Enter the filename to read: ")
    try:
        with open(filename, 'r') as f:
            print("\n--- File Content ---")
            print(f.read())
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
    except PermissionError:
        print(f"Error: You do not have permission to read '{filename}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# Example usage
read_file_with_error_handling()
