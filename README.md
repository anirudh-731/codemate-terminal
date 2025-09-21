# Python AI-Enhanced Command Terminal

## Overview
This project is a **Python-based command terminal** that mimics a real system terminal. It supports standard terminal commands like `ls`, `cd`, `mkdir`, `rm`, as well as **AI-driven natural language commands** such as:

- "create a folder called demo"
- "move file.txt to folder"
- "delete folder test"

The terminal also provides **system monitoring commands** (`cpu`, `mem`, `ps`) and keeps **command history**.

This project was developed for the **Codemate Hackathon 2025** using **Python**, **Flask**, and **psutil**, and demonstrates AI integration without external APIs.

---

## Features

### Mandatory Features
- Python backend to execute commands
- Full-fledged file and directory operations (`ls`, `cd`, `mkdir`, `rm`, etc.)
- Error handling for invalid commands
- Clean CLI and web-based interface (Flask web terminal)
- Integration with system monitoring (`CPU`, `Memory`, `Processes`)

### Optional AI-Enhancements
- Natural language command parsing (create/move/delete using plain English)
- Command history tracking

---

## Setup & Installation

1. Clone the repository:
```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>


Install dependencies:

pip install -r requirements.txt


Run the terminal (web interface):

python terminal_web.py


Open your browser and navigate to:

http://127.0.0.1:5000

Demo

Example commands:

ls
pwd
mkdir demo
cd demo
touch file1.txt
move file1.txt to demo
create a folder called demo_ai
move file1.txt to demo_ai
delete folder demo_ai
cpu
mem
ps 5
history
unknowncmd

Technologies Used

Python 3.x

Flask (Web interface)

psutil (System monitoring)

HTML, JavaScript (Web terminal frontend)