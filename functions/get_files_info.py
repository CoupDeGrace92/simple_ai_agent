import os
from google import genai
from google.genai import types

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


def get_files_info(working_directory, directory="."):
    
    abs_working_dir = os.path.abspath(os.path.expanduser(working_directory))
    abs_target = os.path.abspath(os.path.join(abs_working_dir, directory))
    
    try:
        if os.path.commonpath([abs_target, abs_working_dir]) != abs_working_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if os.path.isdir(abs_target) == False:
            return f'Error: "{directory}" is not a directory'
        
        dir_list = os.listdir(abs_target)
        dir_contents = ''
        
        for i in dir_list:
            if dir_contents == '':
                full = os.path.join(abs_target, i)
                dir_contents = f'- {i}: file_size={os.path.getsize(full)} bytes, is_dir={os.path.isdir(full)}'
            else:
                full = os.path.join(abs_target, i)
                dir_contents = dir_contents + f'\n- {i}: file_size={os.path.getsize(full)} bytes, is_dir={os.path.isdir(full)}'
    
        return(dir_contents)

    except Exception as e:
        return f'Error: {str(e)}'
    

#Testing the function
if __name__ == "__main__":
    result = get_files_info("calculator",".")
    print(result)
