import os
from google.genai import types

from ai_agent.config import MAX_CHARS_TO_READ

def get_file_content(working_directory, file_path):
  try:
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

    valid_target_dir = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    if not valid_target_dir:
      return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target_file):
      return f'Error: File not found or is not a regular file: "{file_path}"'

    with open(target_file, "r") as f:
      file_content_string = f.read(MAX_CHARS_TO_READ)
      if f.read(1):
        file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS_TO_READ} characters]'
    return file_content_string
  except NameError:
    return f"Error: {NameError}"

schema_get_file_content = types.FunctionDeclaration(
  name="get_file_content",
  description="Gets the contents of a specific file limited to 1000 characters",
  parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
      "file_path": types.Schema(
        type=types.Type.STRING,
        description="Path to a file that will have the content readed",
      ),
    },
    required=["file_path"]
  ),
)
