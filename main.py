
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
from config import SYSTEM_PROMPT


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

    ai_answer = client.models.generate_content(
        model = 'gemini-2.0-flash-001', 
        contents = messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=SYSTEM_PROMPT),
        )
    
    for function_call_part in ai_answer.function_calls:
        print(f'Calling function: {function_call_part.name}({function_call_part.args})')


    print(ai_answer.text)
    prompt_tokens = ai_answer.usage_metadata.prompt_token_count
    candidate_tokens = ai_answer.usage_metadata.candidates_token_count
    #print(f"Prompt Tokens Used: {prompt_tokens}\n Candidate Tokens Used: {candidate_tokens} \n Total Tokens Used: {prompt_tokens+candidate_tokens}")
    if args.verbose:
        print(f'User prompt: {args.ai_input}')
        print(f"Prompt tokens: {prompt_tokens}\nResponse tokens: {candidate_tokens}")
    token_toolkit.update_token_totals(prompt_tokens, candidate_tokens)

if __name__ == "__main__":
    __main__()
