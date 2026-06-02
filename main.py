import requests
from git import Repo
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("DIFY_API_KEY")

prompt = input("What project do you want me to build? ")

url = "https://ai-dify-0525.neusoft.edu.cn/v1/chat-messages"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

payload = {
    "inputs": {},
    "query": f"""
You are a senior software engineer.

Generate ONLY executable Python code.

Do not explain.
Do not use markdown.
Do not use ``` blocks.

Project:
{prompt}
""",
    "response_mode": "blocking",
    "user": "musahajji"
}

response = requests.post(
    url,
    headers=headers,
    json=payload
)

try:
    data = response.json()
except Exception:
    print("Response was not JSON:")
    print(response.text)
    exit()

if "answer" not in data:
    print(data)
    exit()

code = data["answer"]

filename = input(
    "Filename (example: calculator.py): "
).strip()

filepath = os.path.join(
    "generated_projects",
    filename
)

print("Saving to:", filepath)

with open(
    filepath,
    "w",
    encoding="utf-8"
) as f:
    f.write(code)

print(f"Saved successfully: {filepath}")
# Connect to repository
repo = Repo(".")

# Stage all changes
repo.git.add(all=True)

# Create commit
repo.index.commit(
    f"AI generated {filename}"
)

# Push to GitHub
origin = repo.remote(name="origin")
origin.push()

print("GitHub updated successfully!")