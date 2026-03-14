import os
from functions.config import CHAR_LIM
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        wd_path = os.path.abspath(working_directory) 
        target_file_path = os.path.normpath(os.path.join(wd_path, file_path))
        valid_target_path = os.path.commonpath([wd_path, target_file_path]) == wd_path
        
        if not valid_target_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(target_file_path, 'r') as file:
            file_contents = file.read(CHAR_LIM)
            if file.read(1):
                file_contents += f'[...File "{file_path}" truncated at {CHAR_LIM} characters]'
        return file_contents
    except Exception as e:
        return f"Error: Could not get file contents: {e}"


schema_get_file_content = types.FunctionDeclaration(
        name="get_file_content",
        description="Reads file contents within the working directory",
        parameters=types.Schema(
            required=["file_path"],
            type=types.Type.OBJECT,
            properties={
                "file_path": types.Schema(
                    type=types.Type.STRING,
                    description="Path to the file to read, relative to the working directory (default is the working directory itself)",
                    ),
                },
            ),
        )
    