import subprocess
import sys
import os

def install(pkg):
    subprocess.check_call([sys.executable, "-m", "pip", "install", pkg])

print("📦 Installing dependencies...")

packages = [
    "requests",
    "python-dotenv",
    "streamlit",
    "pandas"
]

for p in packages:
    install(p)

os.makedirs("data", exist_ok=True)

print("✅ Setup complete")
print("👉 Next: run run.bat")