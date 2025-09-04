from google.genai import types
from config import WORKING_DIRECTORY
from functions.get_file_contents import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file

acceptable_functions = {
    'get_file_content': get_file_content,
    'get_files_info': get_files_info,
    'run_python_file': run_python_file,
    'write_file': write_file,
}

def call_function(function_call_part, verbose=False):
    
    function_name = function_call_part.name
    
    fkwargs = dict(function_call_part.args) #make sure to make fkwargs a shallow copy of the dictionary
    fkwargs['working_directory'] = WORKING_DIRECTORY


    if verbose == True:
        print(f"Calling function: {function_call_part.name}({fkwargs})")
    else:
        print(f' - Calling function: {function_call_part.name}')
    


    if function_call_part.name not in acceptable_functions:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )

   
    func = acceptable_functions[function_name]

    function_result = func(**fkwargs)
    
    
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )