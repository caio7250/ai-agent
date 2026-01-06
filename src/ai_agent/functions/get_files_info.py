import os
from google.genai import types

def get_files_info(working_directory, directory="."):

  working_dir_abs = os.path.abspath(working_directory)
  target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

  if not os.path.isdir(target_dir):
    return f'Error: "{directory}" is not a directory'

  valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
  if not valid_target_dir:
    return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

  try:
    contents_in_dir = os.listdir(target_dir)
    formatted_contents_in_dir = ""
    for content in contents_in_dir:
      content_path = os.path.join(target_dir, content)
      is_dir = os.path.isdir(content_path)
      file_size = os.path.getsize(content_path)
      formatted_contents_in_dir += f"- {content}: file_size={file_size} bytes, is_dir={is_dir}\n"
    return formatted_contents_in_dir
  except NameError:
    return f"Error: {NameError}"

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
