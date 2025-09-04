
import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types
import token_toolkit
import argparse
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_contents import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function
from config import SYSTEM_PROMPT
from config import ITERATION_MAX


def __main__():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description = 'Prompt Gemini to give response')

    #Mandatory arguments in our parser
    parser.add_argument('ai_input', help='Prompt for the AI to answer')

    #Optional arguments in our parser
    parser.add_argument('-v', '--verbose', action='store_true', help='Allows us to see more info about our interaction with Gemini')

    args = parser.parse_args()
    verbose = args.verbose

    messages = [
        types.Content(role='user', parts=[types.Part(text=args.ai_input)])
    ]

    available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
        ]
    )
    iteration = 0
    while iteration < ITERATION_MAX:

        ai_answer = client.models.generate_content(
            model = 'gemini-2.0-flash-001', 
            contents = messages,
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=SYSTEM_PROMPT),
            )

        prompt_tokens = ai_answer.usage_metadata.prompt_token_count
        candidate_tokens = ai_answer.usage_metadata.candidates_token_count

        if args.verbose:
            print(f'User prompt: {args.ai_input}')
            print(f"Prompt tokens: {prompt_tokens}\nResponse tokens: {candidate_tokens}")
        token_toolkit.update_token_totals(prompt_tokens, candidate_tokens)


        for c in ai_answer.candidates:
            messages.append(c.content)

        if not ai_answer.function_calls:
            if getattr(ai_answer,"text",None):
                print(ai_answer.text)

                ai_answer = client.models.generate_content(
                    model = 'gemini-2.0-flash-001', 
                    contents = messages,
                    config=types.GenerateContentConfig(tools=[available_functions], system_instruction=SYSTEM_PROMPT),
                    )
                
                prompt_tokens = getattr(ai_answer.usage_metadata, "prompt_token_count", 0) or 0
                candidate_tokens = getattr(ai_answer.usage_metadata, "candidates_token_count", 0) or 0

                token_toolkit.update_token_totals(int(prompt_tokens), int(candidate_tokens))

                iteration+=1

                if not ai_answer.function_calls:
                    print("Final Result")
                    break
            else:
                raise Exception("No function calls or text returned")
            
        else:
            for function_call_part in ai_answer.function_calls:
                #print(f'Calling function: {function_call_part.name}({function_call_part.args})') #For debugging purposes
                function_call_result = call_function(function_call_part, verbose=verbose)
                try:
                    response_payload = function_call_result.parts[0].function_response.response
                    payload_text = str(response_payload)

                except Exception as e:
                    payload_text = f"Function{function_call_part.name} failed: {e}"
                    response_payload = payload_text
                
                tool_msg = types.Content(
                    role='user', 
                    parts=[types.Part(text=payload_text)]
                )
                messages.append(tool_msg)
                

                if verbose:
                    print(response_payload)
            iteration += 1



if __name__ == "__main__":
    __main__()
