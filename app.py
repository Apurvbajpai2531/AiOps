import subprocess

def read_logs():
    with open("logs.txt", "r") as f:
        return f.read()

def ask_ai(prompt):
    result = subprocess.run(
        ["ollama", "run", "tinyllama"],
        input=prompt,
        text=True,
        capture_output=True
    )
    return result.stdout

def main():
    logs = read_logs()

    prompt = f"""
You are an AIOps expert.

Analyze the logs strictly.

Logs:
{logs}

Give only:
- Errors
- Root cause
- Fix
"""

    response = ask_ai(prompt)

    print(response.strip())

if __name__ == "__main__":
    main()
