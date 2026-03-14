import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        wd_path = os.path.abspath(working_directory) 
        target_file_path = os.path.normpath(os.path.join(wd_path, file_path))
        valid_target_path = os.path.commonpath([wd_path, target_file_path]) == wd_path
        
        
        if not valid_target_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(target_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)

        with open(target_file_path, 'w') as file:
            file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: writing to file: {e}"
    

schema_write_file = types.FunctionDeclaration(
        name="write_file",
        description="Writes text content to the given filename within the working directory (overwriting if the file exists)",
        parameters=types.Schema(
            required=["file_path", "content"],
            type=types.Type.OBJECT,
            properties={
                "file_path": types.Schema(
                    type=types.Type.STRING,
                    description="Path to the file to write, relative to the working directory (default is the working directory itself)",
                    ),
                "content": types.Schema(
                    type=types.Type.STRING,
                    description="Text content written to the file within the working directory"
                    ),
                },
            ),
        )