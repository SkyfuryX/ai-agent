import os
from .config import *

def get_file_content(working_directory, file_path):
    try:
        current_path = os.path.join(working_directory, file_path)
        # abs_work = os.path.abspath(working_directory)
        real_work = os.path.realpath(working_directory)
        real_target = os.path.realpath(current_path)
    
        if not real_target.startswith(real_work):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(real_target):
            return f'Error: File not found is not a regular file "{file_path}"'
        
        with open(real_target, "r") as file:
            contents = file.read()
            
            
        if len(contents) > CHAR_LIMIT:
            return f'{contents[:CHAR_LIMIT]}[...File "{file_path}" truncated at 10000 characters]'
        return contents
    
    except Exception as e:
        return f" Error: {e}"