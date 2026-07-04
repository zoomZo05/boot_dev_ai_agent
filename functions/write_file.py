import os
def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory) #convert to absolute path
        target_dir = os.path.normpath(os.path.join(abs_working_dir, file_path)) # remove relative path
        if os.path.commonpath([abs_working_dir, target_dir]) != abs_working_dir: #check abs_working_dir are parent of target_dir
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        # Ensure all parent directories exist
        os.makedirs(os.path.dirname(target_dir), exist_ok=True)

        # Now you can safely write to the file
        with open(target_dir, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error files: {e}"