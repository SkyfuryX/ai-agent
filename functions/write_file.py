import os
from .config import *

def write_file(working_directory, file_path, content):
    try:
        current_path = os.path.join(working_directory, file_path)
        # abs_work = os.path.abspath(working_directory)
        real_work = os.path.realpath(working_directory)
        real_target = os.path.realpath(current_path)
    
        if not real_target.startswith(real_work):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        with open(real_target, "w") as file:
            file.write(content)
            
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as e:
        return f" Error: {e}"
