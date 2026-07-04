import os
from config import MAX_CHARS
def get_file_content(working_directory: str, file_path: str) -> str:
        try:
            abs_working_dir = os.path.abspath(working_directory) #convert to absolute path
            # if os.path.isabs(file_path):
            #     return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
            target_dir = os.path.normpath(os.path.join(abs_working_dir, file_path)) # remove relative path
            if os.path.commonpath([abs_working_dir, target_dir]) != abs_working_dir: #check abs_working_dir are parent of target_dir
                return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
            if not os.path.isfile(target_dir):
                return f'Error: File not found or is not a regular file: "{file_path}"'
            
            content =""
            with open(target_dir, "r") as f:
                file_content_string = f.read(MAX_CHARS)
                content += file_content_string
                if f.read(1):
                    content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters] \n'
            return content
        except Exception as e:
            return f"Error files: {e}"
 