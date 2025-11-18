# Quick Reference Guide

A cheat sheet for building the Study Buddy chatbot.

## Project Structure

```
jtc_capstone/
├── study_buddy.py          # Main code (start here!)
├── requirements.txt        # Dependencies to install
├── .env                   # Your API key (create from .env.example)
├── data/                  # Auto-created folder for study logs
│   └── study_log.json    # Study history (auto-created)
└── README.md             # Full documentation
```

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set up API key
cp .env.example .env
# Edit .env and add your key

# 3. Run the app
python3 study_buddy.py
```

## Key Concepts

### 1. Class Structure

```python
class StudyBuddy:
    def __init__(self):
        # Setup code runs once when object is created
        self.data = []  # Instance variables use self.

    def my_method(self):
        # All methods take self as first parameter
        self.data.append("something")  # Access instance variables with self.
```

### 2. File I/O with JSON

```python
import json

# READING
with open("file.json", 'r') as f:
    data = json.load(f)  # Converts JSON → Python

# WRITING
with open("file.json", 'w') as f:
    json.dump(data, f, indent=2)  # Converts Python → JSON
```

### 3. Calling Claude API

```python
from anthropic import Anthropic

client = Anthropic(api_key="your-key")

message = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=300,
    system="You are a helpful assistant",  # How Claude should act
    messages=[{
        "role": "user",
        "content": "Hello!"  # What you're asking
    }]
)

response_text = message.content[0].text  # Extract the response
```

### 4. Working with Dates

```python
from datetime import datetime, timedelta

# Get current date/time
now = datetime.now()

# Format as string
date_str = now.strftime("%Y-%m-%d")  # "2025-12-01"
time_str = now.strftime("%H:%M")     # "14:30"

# Calculate dates
yesterday = now - timedelta(days=1)
week_ago = now - timedelta(days=7)
```

### 5. Main Conversation Loop

```python
def run(self):
    while True:  # Infinite loop
        print("Menu:")
        print("1. Option A")
        print("2. Quit")

        choice = input().strip()  # Get user input

        if choice == "1":
            self.do_something()
        elif choice == "2":
            break  # Exit the loop
        else:
            print("Invalid choice")  # Error handling
```

### 6. Error Handling

```python
try:
    # Code that might fail
    result = risky_operation()
except Exception as e:
    # What to do if it fails
    print(f"Error: {e}")
    result = "fallback value"
```

## Common Patterns

### Count items in a list

```python
# Count all items
total = len(my_list)

# Count items matching a condition
count = sum(1 for item in my_list if item["key"] == "value")
```

### Filter a list

```python
# Get items matching a condition
filtered = [item for item in my_list if item["key"] == "value"]
```

### Check if list is empty

```python
if not my_list:
    print("List is empty")
```

### String formatting

```python
name = "Alice"
score = 95

# f-strings (recommended)
message = f"Hello {name}, your score is {score}"

# .format() method
message = "Hello {}, your score is {}".format(name, score)
```

## The 5 Core Methods

### 1. `__init__()`
- Runs when object is created
- Set up data directory, API client, load existing data

### 2. `call_claude()`
- Makes API calls to Claude
- Takes a prompt and system instructions
- Returns Claude's response text

### 3. `start_study_session()`
- Starts Pomodoro timer
- Gets encouragement from Claude
- Calls `suggest_break()` when done

### 4. `log_study_session()`
- Creates a log entry dictionary
- Adds to `self.study_logs`
- Saves to file
- Gives feedback to user

### 5. `run()`
- Main conversation loop
- Displays menu
- Handles user choices
- Calls appropriate methods

## Data Structure

### Study Log Entry

```python
{
    "subject": "Python Programming",
    "what_covered": "Functions and loops",
    "date": "2025-12-01",           # YYYY-MM-DD format
    "time": "14:30",                # HH:MM format
    "timestamp": "2025-12-01T14:30:00"  # ISO format for sorting
}
```

## Debugging Tips

### Print debugging

```python
# See what's in a variable
print(f"study_logs = {self.study_logs}")

# Mark where you are in code
print("DEBUG: About to call API")
```

### Check file contents

```bash
# See what's in your study log
cat data/study_log.json

# Pretty-print JSON
python3 -m json.tool data/study_log.json
```

### Common errors

| Error | Meaning | Fix |
|-------|---------|-----|
| `ModuleNotFoundError` | Library not installed | Run `pip install -r requirements.txt` |
| `FileNotFoundError` | File doesn't exist | Check path, or handle with `if file.exists()` |
| `KeyError` | Dictionary key doesn't exist | Check spelling, or use `.get()` |
| `IndentationError` | Wrong spacing | Use consistent indentation (4 spaces) |
| `NameError` | Variable not defined | Check spelling, make sure it's defined before use |

## Testing Checklist

- [ ] Menu displays correctly
- [ ] Can start a study session
- [ ] Gets encouragement from Claude
- [ ] Can log a study session
- [ ] `data/study_log.json` is created
- [ ] Can view study history
- [ ] Can get review suggestions (with logs)
- [ ] Handles invalid menu choices gracefully
- [ ] Can quit the application
- [ ] Data persists between runs

## Helpful Commands

```bash
# Check Python version (need 3.8+)
python3 --version

# Create virtual environment
python3 -m venv venv

# Activate venv (Mac/Linux)
source venv/bin/activate

# Activate venv (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the app
python3 study_buddy.py

# View study logs
cat data/study_log.json

# Deactivate virtual environment
deactivate
```

## Environment Variables

```bash
# .env file format
ANTHROPIC_API_KEY=sk-ant-your-key-here

# Access in Python
import os
api_key = os.getenv("ANTHROPIC_API_KEY")
```

## Resources

- **Python Docs**: https://docs.python.org/3/
- **Anthropic API**: https://docs.anthropic.com/
- **JSON in Python**: https://docs.python.org/3/library/json.html
- **datetime**: https://docs.python.org/3/library/datetime.html

## Need Help?

1. Read the error message carefully
2. Check this reference guide
3. Look at the comments in `study_buddy.py`
4. Read `STUDENT_WALKTHROUGH.md` for detailed explanations
5. Ask your instructor or team

---

**Pro tip**: Keep this file open while coding! 📌
