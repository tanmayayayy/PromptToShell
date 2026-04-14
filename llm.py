import google.generativeai as genai
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("models/gemini-2.5-flash")


def generate_command(query: str) -> str:
    prompt = f"""
    You are a CLI expert.

    Convert the user instruction into a valid command.

    Rules:
    - Only output the command
    - No explanation
    - Use only git, npm, or pip
    - Ensure command is safe

    Instruction: {query}
    """

    response = model.generate_content(prompt)
    try:
        return response.text.strip()
    except:
        return "DANGEROUS_COMMAND"


def explain_command(cmd: str) -> str:
    prompt = f"Explain this command in one short line: {cmd}"

    response = model.generate_content(prompt)

    try:
        return response.text.strip()
    except:
        return "DANGEROUS_COMMAND"