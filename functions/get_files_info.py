import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        wd_absolute_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(wd_absolute_path, directory))
        valid_target_dir = os.path.commonpath([wd_absolute_path, target_dir]) == wd_absolute_path
        
        if not valid_target_dir:
            return f"Error: Cannot list {directory} as it is outside the permitted working directory"
        
        if not os.path.isdir(target_dir):
            return f"Error: {target_dir} is not a directory"
        
        target_list = os.listdir(target_dir)
        target_content = f"Result for '{directory}' directory:\n"
        if directory == ".":
            target_content = f"Result for current directory:\n"
        for target in target_list:
            name = target
            target_abs_path = os.path.normpath(os.path.join(target_dir, target))

            try:
                filesize = os.path.getsize(target_abs_path)
            except:
                return f"Error: {name} does not exist or is inaccessible!"
            is_dir = os.path.isdir(target_abs_path)
            target_content += f"- {name}: file_size={filesize}, is_dir={is_dir}\n"
        target_content = target_content.rstrip("\n")
        return target_content
    except Exception as e:
        return "Error listing files: {e}"
    

schema_get_files_info = types.FunctionDeclaration(
        name="get_files_info",
        description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
        parameters=types.Schema(
            type=types.Type.OBJECT,
            properties={
                "directory": types.Schema(
                    type=types.Type.STRING,
                    description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
                    ),
                },
            ),
        )
