import os
from .config import *
from google.genai import types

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
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the provided content to the specified file name, creating that file if it doesn't exist, and overwriting existing content; constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself."),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file, relative to the working directory."),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to be writen to the file",
            ),
        },
    ),
)
