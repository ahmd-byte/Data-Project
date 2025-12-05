# 🛠️ Intelligent Automation CLI

A developer productivity tool built with **Typer** and **Rich** to automate mundane tasks.

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![Typer](https://img.shields.io/badge/Typer-CLI-white)
![Git](https://img.shields.io/badge/Git-Automation-orange?logo=git)

## ⚡ Overview

This CLI tool acts as your personal developer assistant. It standardizes project creation, keeps your workspace clean, and automates version control operations, saving you minutes every single day.

## 🚀 Features

- **`scaffold`**: Instantly generate project boilerplate (Python, Web).
- **`clean`**: Organize messy directories (like Downloads) by file type.
- **`git-sync`**: One-command add, commit, and push workflow.

## 📦 Installation

```bash
# Clone the repo
git clone https://github.com/yourusername/automation-cli.git
cd automation-cli

# Install dependencies
pip install typer[all] rich gitpython
```

## 🎮 Usage

Run the tool directly:

```bash
python main.py [COMMAND]
```

### 1. Scaffold a New Project
Create a production-ready Python project structure:
```bash
python main.py scaffold my-new-app --type python
```
*Creates: `src/`, `tests/`, `README.md`, `.gitignore`, `main.py`*

### 2. Clean Your Downloads
Organize files into `Images/`, `Docs/`, `Code/`:
```bash
python main.py clean "C:\Users\You\Downloads"
```

### 3. Auto-Sync Git
Add, commit, and push in one go:
```bash
python main.py git-sync --message "Update feature"
```

## 🛠️ Tech Stack

- **Typer**: For building modern, robust CLI applications.
- **Rich**: For beautiful, colored terminal output.
- **GitPython**: For programmatic git operations.
- **Pathlib**: For cross-platform file system handling.

## 🔮 Future Enhancements

- [ ] Add `deploy` command for AWS/Heroku
- [ ] Add `todo` command for local task management
- [ ] Compile to a standalone `.exe` using PyInstaller

## 📄 License

MIT License.
