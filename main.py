import os, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import  schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file
from functions.config import *


def call_function(function_call_part, verbose=False):
    function_name, args = function_call_part.name, function_call_part.args
    if verbose == True:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    match(function_call_part.name):
        case "get_files_info":
            if len(args) == 0:
                function_result = get_files_info(WORKING_DIR, '.')
            else:
                function_result = get_files_info(WORKING_DIR, args["directory"])
        case "get_file_content":
            function_result = get_file_content(WORKING_DIR, args["file_path"])
        case "write_file":
            function_result = write_file(WORKING_DIR, args["file_path"], args["content"])
        case "run_python_file":
            function_result = run_python_file(WORKING_DIR, args["file_path"])
        case _:
            return types.Content(
                role="tool",
                parts=[
                    types.Part.from_function_response(
                        name=function_name,
                        response={"error": f"Unknown function: {function_call_part.name}"},
                    )
                ],
            )
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )
    
def main():
    
    if len(sys.argv) < 2:
        sys.exit(1)
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    
    verbose = False
    if "--verbose" in sys.argv:
        verbose = True
    
    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file,
        ]
    )
    
    loops = 0
    messages = [sys.argv[1]]
    
    while loops <= 20:
        try:
            loops += 1
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=messages,
                config=types.GenerateContentConfig(
                tools=[available_functions], 
                system_instruction=SYSTEM_PROMPT)
            )
            for item in response.candidates:
                messages.append(item.content)
                
            if verbose:  
                print(response.text,f"\nUser prompt: {sys.argv[1]}",f"\nPrompt tokens: {response.usage_metadata.prompt_token_count}",f"\nResponse tokens: {response.usage_metadata.candidates_token_count}")
            if response.function_calls != None:
                for i in range(len(response.function_calls)):
                    function_call_part = response.function_calls[i]
                    try:
                        function_call_result = call_function(function_call_part, verbose)
                        if (not function_call_result.parts
                        or not function_call_result.parts[0]):
                            raise Exception("empty function call result")
                        messages.append(types.Content(role="user", 
                                            response=function_call_result.parts[0].function_response.response,))  # must be a dict/JSON-serializable                                        
                        if verbose == True:   
                            print(f"-> {function_call_result.parts[0].function_response.response}")  
                    except Exception as e:
                        raise Exception(f"Error: {e}")             
            if getattr(response, "text", None):
                print("Final response:")
                print(response.text)
                break               
                    
        except Exception as e:
            messages.append(f'Error: {e}')

if __name__ == "__main__":
    main()




