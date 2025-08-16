def file_read_write(input_file, output_file):
    try:
        # Open the input file and read its content
        with open(input_file, 'r') as f:
            content = f.read()

        # Modify the content (example: convert text to uppercase)
        modified_content = content.upper()

        # Write modified content to a new file
        with open(output_file, 'w') as f:
            f.write(modified_content)

        print(f"Modified content written to {output_file}")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# Example usage
file_read_write("input.txt", "output.txt")
