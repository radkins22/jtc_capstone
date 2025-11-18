# Student Walkthrough: Building the Study Buddy Chatbot

This guide walks you through the Study Buddy code **line by line**, explaining what each part does and why it's there.

## Table of Contents
1. [Project Overview](#project-overview)
2. [Understanding the Imports](#understanding-the-imports)
3. [The StudyBuddy Class](#the-studybuddy-class)
4. [Initialization (`__init__`)](#initialization-__init__)
5. [Loading and Saving Data](#loading-and-saving-data)
6. [Calling the Claude AI API](#calling-the-claude-ai-api)
7. [Core Features](#core-features)
8. [The Main Loop](#the-main-loop)
9. [Testing Your Code](#testing-your-code)

---

## Project Overview

**What we're building**: A chatbot that helps students study using the Pomodoro technique.

**Key concepts you'll learn**:
- How to structure a Python class
- How to read/write files (JSON)
- How to call an AI API
- How to build a simple conversation flow
- How to handle errors gracefully

**Total lines of code**: ~450 lines (with comments)

---

## Understanding the Imports

At the top of `study_buddy.py`, we import libraries we need:

```python
import os  # For file and directory operations
import json  # For reading/writing JSON data
from datetime import datetime, timedelta  # For handling dates and times
from pathlib import Path  # For easier file path handling
import time  # For the Pomodoro timer
from typing import List, Dict  # For type hints (makes code clearer)

from dotenv import load_dotenv  # Load environment variables from .env file
from anthropic import Anthropic  # Anthropic SDK for calling Claude AI

load_dotenv()  # Actually load the .env file
```

**Why each import matters**:
- `os`: We use this to get the API key from environment variables
- `json`: We save study logs as JSON (JavaScript Object Notation - a data format)
- `datetime`: We need to track when students study
- `Path`: Makes it easy to work with file paths on any operating system
- `time`: Used for the Pomodoro timer (though we use a short demo version)
- `typing`: Helps us write clearer code by specifying what type of data functions expect
- `dotenv`: Loads our secret API key from the `.env` file
- `anthropic`: The official library for calling Claude AI

---

## The StudyBuddy Class

A **class** is like a blueprint for creating objects. Our `StudyBuddy` class contains all the logic for the chatbot.

```python
class StudyBuddy:
    """
    The main Study Buddy chatbot class.
    """
```

Think of a class as a container that holds:
- **Data** (attributes): like `self.study_logs`, `self.session_length`
- **Functions** (methods): like `start_study_session()`, `log_study_session()`

---

## Initialization (`__init__`)

When you create a `StudyBuddy` object, Python automatically calls `__init__()`. This is where we set everything up.

### Part 1: Set up the data directory

```python
def __init__(self):
    # Path where we'll store study logs
    self.data_dir = Path("data")

    # Create the data directory if it doesn't exist
    self.data_dir.mkdir(exist_ok=True)

    # The specific file where we'll save study sessions
    self.study_log_file = self.data_dir / "study_log.json"
```

**What's happening**:
1. `Path("data")` creates a path object pointing to a "data" folder
2. `.mkdir(exist_ok=True)` creates the folder (if it doesn't exist, no error)
3. `self.data_dir / "study_log.json"` creates the full path to our log file

**Why `self.`?** The `self.` prefix means "this belongs to this specific StudyBuddy object". It's how we save data that persists across different methods.

### Part 2: Set up the Claude AI client

```python
# Get the API key from environment variables
api_key = os.getenv("ANTHROPIC_API_KEY")

# Check if the API key exists
if not api_key:
    print("ERROR: ANTHROPIC_API_KEY not found!")
    exit(1)

# Create the Anthropic client
self.client = Anthropic(api_key=api_key)
```

**What's happening**:
1. `os.getenv()` looks for `ANTHROPIC_API_KEY` in environment variables (loaded from `.env`)
2. We check if it exists (if not, we exit with an error message)
3. We create an `Anthropic` client object that we'll use to call Claude

**Error handling**: The `if not api_key:` check prevents the app from crashing later.

### Part 3: Set up defaults

```python
# Pomodoro session length in seconds (25 minutes = 1500 seconds)
self.session_length = 1500

# Break length in seconds (5 minutes = 300 seconds)
self.break_length = 300

# Load existing study logs
self.study_logs = self.load_study_logs()
```

**What's happening**:
- We define how long study sessions and breaks should be
- We load any existing study logs from the file (so data persists!)

---

## Loading and Saving Data

These methods handle reading/writing our study log file.

### Loading Data

```python
def load_study_logs(self) -> List[Dict]:
    """Load study logs from the JSON file."""

    if self.study_log_file.exists():
        with open(self.study_log_file, 'r') as f:
            return json.load(f)
    else:
        return []
```

**Step by step**:
1. Check if the file exists (`.exists()`)
2. If yes, open it in read mode (`'r'`)
3. Use `json.load()` to convert JSON text into a Python list
4. If no file exists, return an empty list `[]`

**The `with` statement**: Automatically closes the file when done (good practice!)

**Return type `-> List[Dict]`**: This is a type hint. It tells us this function returns a list of dictionaries.

### Saving Data

```python
def save_study_logs(self):
    """Save study logs to the JSON file."""

    with open(self.study_log_file, 'w') as f:
        json.dump(self.study_logs, f, indent=2)
```

**Step by step**:
1. Open the file in write mode (`'w'`)
2. Use `json.dump()` to convert our Python list to JSON and write it
3. `indent=2` makes the JSON file human-readable (nice formatting)

---

## Calling the Claude AI API

This is the **most important** method - it's how we talk to Claude!

```python
def call_claude(self, prompt: str, system_prompt: str = "") -> str:
    """Call the Claude AI API to get a response."""

    try:
        message = self.client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=300,
            system=system_prompt,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return message.content[0].text

    except Exception as e:
        print(f"Error calling Claude API: {e}")
        return "I'm having trouble connecting right now. Let's keep going!"
```

**Breaking it down**:

1. **`try...except`**: Error handling! If the API call fails, we don't crash
2. **`self.client.messages.create()`**: This is the actual API call
3. **`model`**: Which version of Claude to use
4. **`max_tokens`**: Maximum length of Claude's response (keeps it short)
5. **`system`**: Instructions for how Claude should behave
6. **`messages`**: The conversation - we send a user message
7. **`return message.content[0].text`**: Extract the text from Claude's response

**Why the fallback?** If there's no internet or the API is down, we return a friendly message instead of crashing.

---

## Core Features

### 1. Starting a Study Session

```python
def start_study_session(self, subject: str):
    """Start a Pomodoro study session."""

    print(f"\n🎯 Great! Let's do a 25-minute focus session on {subject}.")
    print("I'll check in when time's up. Good luck!\n")

    # Get an encouraging message from Claude
    encouragement = self.get_encouragement(subject)
    print(f"💡 {encouragement}\n")

    # Start the timer (3 seconds for demo, 1500 for real)
    print("Timer started... ", end="", flush=True)
    time.sleep(3)
    print("Time's up! ⏰\n")

    # Suggest a break
    self.suggest_break(subject)
```

**Key points**:
- `f"..."` is an f-string - lets us insert variables into strings
- `time.sleep(3)` pauses for 3 seconds (simulating the timer)
- We call `self.get_encouragement()` to get an AI message
- We call `self.suggest_break()` to ask if they want to log

### 2. Logging a Study Session

```python
def log_study_session(self, subject: str, what_covered: str):
    """Log a completed study session."""

    # Create a study log entry
    log_entry = {
        "subject": subject,
        "what_covered": what_covered,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "time": datetime.now().strftime("%H:%M"),
        "timestamp": datetime.now().isoformat()
    }

    # Add to our list
    self.study_logs.append(log_entry)

    # Save to file
    self.save_study_logs()

    # Give feedback
    subject_count = sum(1 for log in self.study_logs if log["subject"].lower() == subject.lower())
    print(f"\n✅ Logged! You've studied {subject} {subject_count} time(s).")
```

**Key points**:
- We create a **dictionary** with the study info
- `datetime.now()` gets the current date/time
- `.strftime()` formats the date/time as text
- We add the entry to `self.study_logs` list
- We save immediately (data persistence!)
- We count how many times they've studied this subject

**The counting logic**: `sum(1 for log in self.study_logs if ...)` is a list comprehension that counts matching entries.

### 3. Getting Review Suggestions

```python
def get_review_suggestions(self):
    """Get AI-powered suggestions for what to review."""

    if not self.study_logs:
        print("\n💡 You haven't logged any study sessions yet!")
        return

    # Create a summary of study history
    study_summary = self.create_study_summary()

    # Create a prompt for Claude
    prompt = f"""Based on this study history, suggest what to review:

Study history:
{study_summary}
"""

    system_prompt = "You are a helpful study advisor..."

    # Get suggestion from Claude
    suggestion = self.call_claude(prompt, system_prompt)
    print("💡 Review Suggestion:")
    print(suggestion)
```

**Key points**:
- We check if there are any logs first
- We create a summary of all study sessions
- We send this to Claude with instructions
- Claude analyzes it and gives suggestions

---

## The Main Loop

This is where the magic happens - the conversation loop!

```python
def run(self):
    """Main conversation loop."""

    # Display welcome message
    print("\n" + "=" * 60)
    print("🎓 STUDY BUDDY - Your AI Study Assistant")
    # ... more welcome text ...

    # Main loop
    while True:
        print("What would you like to do?")
        # ... display menu ...

        choice = input().strip()

        if choice == "1":
            # Start study session
            # ...
        elif choice == "2":
            # Log session
            # ...
        elif choice == "5":
            print("\n👋 Great work today!")
            break  # Exit the loop
        else:
            print("\n❌ Sorry, I didn't understand that.")
```

**How it works**:
1. `while True:` creates an infinite loop
2. We display the menu
3. We get user input with `input()`
4. We use `if/elif/else` to handle each choice
5. `break` exits the loop (when user quits)

**The `.strip()` method**: Removes extra spaces from input

---

## Testing Your Code

### Step 1: Check for Syntax Errors

```bash
python3 study_buddy.py
```

If there are no error messages and the menu appears, great!

### Step 2: Test Each Feature

1. **Test Study Session**:
   - Choose option 1
   - Enter "Math"
   - You should see encouragement from Claude
   - Timer should count down (3 seconds in demo)

2. **Test Logging**:
   - Choose option 2
   - Enter a subject and what you covered
   - Check that `data/study_log.json` was created

3. **Test History**:
   - Choose option 3
   - You should see your logged session

4. **Test Review Suggestions**:
   - Choose option 4
   - Claude should analyze your logs and give suggestions

### Step 3: Test Error Handling

1. **Test invalid input**:
   - Try entering "abc" at the menu
   - You should see an error message (not a crash!)

2. **Test with no API key**:
   - Rename your `.env` file temporarily
   - Run the app - you should see a clear error message

---

## Common Questions

**Q: Why do we use a class instead of just functions?**
A: Classes let us group related data and functions together. `self.study_logs` persists across different methods.

**Q: What's the difference between a method and a function?**
A: A method is a function that belongs to a class. It takes `self` as the first parameter.

**Q: Why JSON instead of a regular text file?**
A: JSON is structured, easy to read/write in Python, and widely used in web development.

**Q: Can I use OpenAI instead of Claude?**
A: Yes! You'd just need to change the API calls. The structure stays the same.

**Q: How do I make the timer actually 25 minutes?**
A: Change `time.sleep(3)` to `time.sleep(self.session_length)` in the `start_study_session()` method.

---

## Next Steps

Now that you understand the code:

1. **Customize it**: Change messages, add features, try different prompts
2. **Debug it**: If something breaks, read the error message and trace it back
3. **Extend it**: Add new features from the "Customization Ideas" in README.md
4. **Apply it**: Use the same patterns for other capstone projects

---

## Key Takeaways

✅ **Classes organize code** - group related data and functions
✅ **API calls are simple** - just HTTP requests with authentication
✅ **JSON is your friend** - easy way to save structured data
✅ **Error handling is critical** - use try/except and check for None/empty
✅ **Comments explain WHY** - code shows WHAT, comments explain WHY

**You're now ready to build your own AI chatbots! 🚀**
