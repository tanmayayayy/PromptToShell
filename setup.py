from setuptools import setup, find_packages

setup(
    name="prompttoshell",
    version="0.1.0",
    packages=find_packages(),
    py_modules=["main", "llm", "safety", "utils", "config"],
    install_requires=[
        "typer[all]",
        "rich",
        "google-genai",
        "python-dotenv"
    ],
    entry_points={
        "console_scripts": [
            "prompttoshell=main:app"
        ],
    },
)