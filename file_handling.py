# file_read_write.py

def modify_file(input_file, output_file):
    try:
        with open(input_file, "r") as f:
            content = f.read()
        
        # Modify content (example: make it uppercase)
        modified_content = content.upper()
        
        with open(output_file, "w") as f:
            f.write(modified_content)
        
        print(f"File has been modified and saved as {output_file}")
    
    except FileNotFoundError:
        print(f"Error: The file '{input_file}' does not exist.")
    except PermissionError:
        print(f"Error: You don't have permission to read/write the file.")
    except Exception as e:
        print(f"Unexpected error: {e}")


# Example usage
if __name__ == "__main__":
    input_filename = input("Enter the name of the file to read: ")
    output_filename = "modified_" + input_filename
    modify_file(input_filename, output_filename)
