import os, subprocess, sys
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    try:
        current_path = os.path.join(working_directory, file_path)
        abs_work = os.path.abspath(working_directory)
        real_work = os.path.realpath(working_directory)
        real_target = os.path.realpath(current_path)
        

        if not real_target.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file.'
        if not os.path.exists(real_target):
            return f'Error: File "{file_path}" not found.'
        if not real_target.startswith(real_work):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        
        process = subprocess.run([sys.executable, real_target, *args], timeout=30,cwd=real_work, capture_output=True, text=True)
        if process.returncode != 0:
            return f"Process exited with code {process.returncode}"
        elif process.stdout == None:
            return f"No output produced"
        elif process.stdout == '':
            return f"STDOUT: {process.stdout}, STDERR: {process.stderr}"
        return f"STDOUT: {process.stdout}"
         
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the requested functions and passes along additional arguements; constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself."),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file, relative to the working directory."),
            "args": types.Schema(
                type=types.Type.STRING,
                description="Additional arguments passed to the called function",
            ),
        },
    ),
)