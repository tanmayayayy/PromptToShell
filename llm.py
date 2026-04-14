from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)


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

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    try:
        return response.text.strip()
    except:
        return "DANGEROUS_COMMAND"


def explain_command(cmd: str) -> str:
    prompt = f"Explain this command in one short line: {cmd}"

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    try:
        return response.text.strip()
    except:
        return "DANGEROUS_COMMAND"