import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        wd_path = os.path.abspath(working_directory) 
        target_file_path = os.path.normpath(os.path.join(wd_path, file_path))
        valid_target_path = os.path.commonpath([wd_path, target_file_path]) == wd_path
        
        if not valid_target_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file_path]
        if args != None:
            command.extend(args)
        completed_process = subprocess.run(command, cwd=wd_path, capture_output=True, text=True, timeout=30)
        output = ""
        if completed_process.returncode != 0:
            output += f'Process exited with code {completed_process.returncode}'
        if not completed_process.stdout and not completed_process.stderr:
            output += f'No output produced'
        if completed_process.stdout:
            output += f'STDOUT: {completed_process.stdout}'
        if completed_process.stderr:
            output += f'STDERR: {completed_process.stderr}'
        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
        name="run_python_file",
        description="Executes Python file within the working directory",
        parameters=types.Schema(
            required=["file_path"],
            type=types.Type.OBJECT,
            properties={
                "file_path": types.Schema(
                    type=types.Type.STRING,
                    description="Path to the file to run, relative to the working directory (default is the working directory itself)",
                    ),
                "args": types.Schema(
                    type=types.Type.ARRAY,
                    description="If optional argument is passed, will execute with the given argument",
                    items=types.Schema(
                        type=types.Type.STRING
                        ),
                    ),
                },
            ),
        )