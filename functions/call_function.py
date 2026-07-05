import json
from collections.abc import Callable
from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file

function_map: dict[str, Callable[..., str]] = {
"get_file_content": get_file_content,
"get_files_info": get_files_info,
"run_python_file":run_python_file,
"write_file":write_file,
}

def call_function(tool_call, verbose: bool = False) -> dict:

    function_name = tool_call.function.name
    # have "filename" key in dict
    function_args = json.loads(tool_call.function.arguments or "{}")
    function_args["working_directory"] = "./calculator"

    if verbose:
        print(f" - Calling function: {function_name}({function_args})")
    else:
        print(f" - Calling function: {function_name}")

    # Different functions take different arguments (e.g., write_file needs filename and content, while get_files_info just needs working_directory) ** help on this
    # **function_args, the dictionary keys must match the function's parameter names
    result = function_map[function_name](**function_args)

    return {
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": result,
}
