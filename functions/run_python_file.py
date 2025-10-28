import os, subprocess, sys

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
        return f"STDOUT: {process.stdout}"
         
    except Exception as e:
        return f"Error: executing Python file: {e}"