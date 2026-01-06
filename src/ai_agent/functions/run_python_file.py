import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
  try:
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

    valid_target_dir = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    if not valid_target_dir:
      return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
      return f'Error: "{file_path}" does not exist or is not a regular file'

    if file_path[-3:] != ".py":
      return f'Error: "{file_path}" is not a Python file'

    command = ["python", target_file]
    if args is not None:
      command.extend(args)

    command_result = subprocess.run(command, capture_output=True, text=True, timeout=30)
    result_string = ""

    if command_result.returncode != 0:
      result_string += f"Process exited with code X"

    if command_result.stdout is None or command_result.stderr is None:
      result_string += f"No output produced"
    else:
      result_string += f"STDOUT:{command_result.stdout}"
      result_string += f"STDERR:{command_result.stderr}"

    return result_string

  except NameError:
    return f"Error: executing Python file: {NameError}"

schema_run_python_file = types.FunctionDeclaration(
  name="run_python_file",
  description="Runs a python file and outputs its results as string",
  parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
      "file_path": types.Schema(
        type=types.Type.STRING,
        description="Path to a file that will be runned",
      ),
      "args":types.Schema(
        type=types.Type.ARRAY,
        description="Command line arguments to be passed with the run command",
        items= types.Schema(
          type=types.Type.STRING,
          description="Items in the args to be runned with",
        ),
      ),
    },
    required=["file_path"]
  ),
)