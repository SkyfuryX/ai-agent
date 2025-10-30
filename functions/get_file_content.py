import os
from .config import *
from google.genai import types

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
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Retrieves the contents of a requested file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory."),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file, relative to the working directory.",
            ),
        },
    ),
)