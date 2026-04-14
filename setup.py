from setuptools import setup

setup(
    name="prompttoshell",
    version="0.1",
    py_modules=["main", "llm", "safety", "utils", "cli","config"],
    install_requires=[
        "typer",
        "rich",
        "google-generativeai",
        "python-dotenv"
    ],
    entry_points={
        "console_scripts": [
            "ask=cli:app"
        ],
    },
)