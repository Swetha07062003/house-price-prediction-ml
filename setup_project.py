import os

# -----------------------------
# Folder structure
# -----------------------------
folders = [
    "data",
    "notebooks",
    "src",
    "models",
    "outputs",
    "images"
]

# -----------------------------
# File structure
# -----------------------------
files = [
    "main.py",
    "README.md",
    "requirements.txt",
    ".gitignore",
    "src/preprocess.py",
    "src/train.py",
    "src/predict.py"
]

# -----------------------------
# Create folders
# -----------------------------
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# -----------------------------
# Create files
# -----------------------------
for file in files:
    with open(file, "w") as f:
        f.write("")

# -----------------------------
# Add basic .gitignore
# -----------------------------
with open(".gitignore", "w") as f:
    f.write("venv/\n")
    f.write("__pycache__/\n")
    f.write("*.pyc\n")
    f.write("models/\n")
    f.write(".env\n")

# -----------------------------
# Add requirements.txt
# -----------------------------
with open("requirements.txt", "w") as f:
    f.write("pandas\nnumpy\nmatplotlib\nseaborn\nscikit-learn\n")

print("✅ Project structure created successfully!")