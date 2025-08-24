import os
from google.genai import types, Client
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.get_file_content import get_file_content, schema_get_file_content
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.write_file import write_file, schema_write_file

# --- System prompt ---
system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. 
You do not need to specify the working directory in your function calls as it is automatically injected.
"""

# --- Available functions ---
available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ]
)

# --- Check API key ---
api_key = os.getenv("GENAI_API_KEY")
if not api_key:
    raise RuntimeError("GENAI_API_KEY environment variable not set!")

# --- Create client ---
client = Client(api_key=api_key)

# --- Function to call LLM-decided functions ---
def call_function(function_call_part, verbose=False):
    func_name = function_call_part.name
    func_args = dict(function_call_part.args)
    func_args["working_directory"] = "./calculator"

    if verbose:
        print(f"Calling function: {func_name}({func_args})")
    else:
        print(f" - Calling function: {func_name}")

    try:
        if func_name == "get_files_info":
            result = get_files_info(**func_args)
        elif func_name == "get_file_content":
            result = get_file_content(**func_args)
        elif func_name == "run_python_file":
            result = run_python_file(**func_args)
        elif func_name == "write_file":
            result = write_file(**func_args)
        else:
            return types.Content(
                role="tool",
                parts=[
                    types.Part.from_function_response(
                        name=func_name,
                        response={"error": f"Unknown function: {func_name}"}
                    )
                ]
            )
    except Exception as e:
        result = f"Error calling function: {e}"

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=func_name,
                response={"result": result}
            )
        ]
    )

# --- Main loop ---
if __name__ == "__main__":
    import sys

    verbose = "--verbose" in sys.argv
    user_prompt = " ".join(arg for arg in sys.argv[1:] if arg != "--verbose")

    # Wrap user input as a Content/Part
    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=user_prompt)]
        )
    ]

    # Use a guaranteed available model
    model_name = "gemini-1.5-flash"  # change to "code-bison-001" if working with code primarily

    try:
        response = client.models.generate_content(
            model=model_name,
            contents=messages,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                tools=[available_functions]
            )
        )
    except Exception as e:
        print(f"Error generating content: {e}")
        sys.exit(1)

    # Handle function calls if present
    if response.function_calls:
        for call in response.function_calls:
            call_result = call_function(call, verbose=verbose)
            if verbose:
                print(f"-> {call_result.parts[0].function_response.response}")
    else:
        # Print plain text if no function call
        if response.text:
            print(response.text)
