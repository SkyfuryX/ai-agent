from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

tests = [
    # run_python_file("calculator", "main.py"), #(should print the calculator's usage instructions)
    # run_python_file("calculator", "main.py", ["3 + 5"]), #(should run the calculator... which gives a kinda nasty rendered result)
    # run_python_file("calculator", "tests.py"),
    # run_python_file("calculator", "../main.py"), #(this should return an error)
    # run_python_file("calculator", "nonexistent.py"), #(this should return an error)
    # run_python_file("calculator", "lorem.txt") #(this should return an error)
    # ]

    # # write_file tests
    # write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"),
    # write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
    # write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    # ]

    # get_file_content tests
    get_file_content("calculator", "main.py"),
    # get_file_content("calculator", "pkg/calculator.py"),
    # get_file_content("calculator", "/bin/cat"), # (this should return an error string)
    # get_file_content("calculator", "pkg/does_not_exist.py") # (this should return an error string)  
    ]  
    
    # get_files_info tests
    # get_files_info("./calculator"),
    # get_files_info("calculator", "pkg"),
    # # get_files_info("calculator", "/bin"),
    # # get_files_info("calculator", "../")
    # ]


for test in tests:
    print(test)