import subprocess
import shlex

def execute_command(cmd: str):
    subprocess.run(shlex.split(cmd), shell=False)
