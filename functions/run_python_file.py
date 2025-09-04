import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the specified Python file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the Python file to run.  Default to finding the file in the working_directory if not specified",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="The list of optional arguments to pass the Python file, can be no arguments" 
            )
        },
        required=["file_path"],
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(os.path.expanduser(working_directory))
    abs_target = os.path.abspath(os.path.join(abs_working_dir, file_path))
    
    try:
        if os.path.commonpath([abs_target, abs_working_dir]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(abs_target) == False:
            return f'Error: File "{file_path}" not found'
        if str(abs_target).endswith('.py') == False:
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", abs_target]
        if args:
            command.extend(args)

        result = subprocess.run(command, timeout=30, capture_output=True, text=True, cwd=working_directory)
        substdout = result.stdout
        substderr = result.stderr
        exit_code = result.returncode

        output_string = ''
        output_string += f'STDOUT: {substdout}\nSTDERR: {substderr}'

        if not substdout and not substderr:
            output_string = 'No output produced'

        #We have this loop last in case the process fails silently.
        if exit_code != 0:
            output_string += f'\nProcess exited with code {exit_code}'
        
        return output_string

    except Exception as e:
        return f'Error: executing Python file: {str(e)}'