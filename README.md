# PromptToShell

PromptToShell is a simple CLI tool that converts natural language instructions into shell commands using Google's Gemini AI. It focuses on helping you with `git`, `npm`, and `pip` commands while ensuring safety through basic keyword filtering.

## Features

- **Natural Language to Shell**: Just describe what you want to do.
- **Safety First**: Blocks potentially dangerous commands.
- **Command Explanation**: Explains what the suggested command does before you execute it.
- **Execution Control**: Choose to execute, copy, or cancel.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/PromptToShell.git
   cd PromptToShell
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up your Gemini API Key:
   - Create a `.env` file based on `.env.example`.
   - Add your [Gemini API Key](https://aistudio.google.com/app/apikey).

## Usage

Run the tool using the `main.py` script:

```bash
python main.py "create a new git branch called feature-xyz"
```

Or install it as a package:

```bash
pip install -e .
prompttoshell "install the requests library using pip"
```

## Security

PromptToShell includes a basic safety layer that checks for blocked keywords like `rm -rf`, `shutdown`, etc. Always review the command and its explanation before choosing to execute it.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
