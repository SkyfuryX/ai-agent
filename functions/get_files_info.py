# The directory parameter should be treated as a relative path within the working_directory. 
# Use os.path.join(working_directory, directory) to create the full path, then validate it stays within the working directory boundaries.

import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        current_path = os.path.join(working_directory, directory)
        abs_work = os.path.abspath(working_directory)
        real_work = os.path.realpath(working_directory)
        real_target = os.path.realpath(current_path)
    
        if not real_target.startswith(real_work):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(real_target):
            return f'Error: "{directory}" is not a directory'
       
        # if os.pathstartswith(f"~\{working_directory}"
        # return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        for item in os.listdir(current_path):
            if os.path.isfile(os.path.join(real_target,item)):
                print(f"- {item}: file_size={os.path.getsize(os.path.join(current_path, item))} bytes, is_dir=False")
            if os.path.isdir(os.path.join(real_target,item)):
                print(f"- {item}: file_size={os.path.getsize(os.path.join(current_path, item))} bytes, is_dir=True")
    
    except Exception as e:
        return f" Error: {e}"
                
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
    
   