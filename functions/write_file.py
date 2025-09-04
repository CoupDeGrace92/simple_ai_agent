import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Overwrites <contents> into the specified file and gives the character length of the written contents",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path of the file the function writes to. Default to the working_directory if not specified",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The specific string the function is overwriting the file with"
            )
        },
    ),
)

def write_file(working_directory, file_path, content):
    abs_working_dir = os.path.abspath(os.path.expanduser(working_directory))
    abs_target = os.path.abspath(os.path.join(abs_working_dir, file_path))

    try:
        if os.path.commonpath([abs_target, abs_working_dir]) != abs_working_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(os.path.dirname(abs_target)) == False:
            os.makedirs(os.path.dirname(abs_target))

        with open(abs_target, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error: {str(e)}'
