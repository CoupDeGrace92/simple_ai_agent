import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(os.path.expanduser(working_directory))
    abs_target = os.path.abspath(os.path.join(abs_working_dir, file_path))

    try:
        if os.path.commonpath([abs_target, abs_working_dir]) != abs_working_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(abs_target) == False:
            return f'Error: File not found or is not a regular file:"{file_path}"'
    
        with open(abs_target, "r") as f:
            file_contents_string = f.read(MAX_CHARS)
            if len(f.read()) > MAX_CHARS:
                file_contents_string += f'[...File "{file_path} truncated at {MAX_CHARS} characters]'
        return file_contents_string
    
    except Exception as e:
        return f'Error: {str(e)}'