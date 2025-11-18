# Instructor Notes: Study Buddy Chatbot Reference Implementation

## Overview

This is a **complete, production-ready reference implementation** of the Study Buddy Chatbot capstone project. It's designed to be:

- **Beginner-friendly**: Extensively commented with explanations
- **Educational**: Demonstrates best practices in Python, API integration, and conversation design
- **Extensible**: Students can easily add features and customize it
- **Well-documented**: Multiple guides for different learning styles

## What's Included

### Core Files

1. **`study_buddy.py`** (17KB, ~450 lines with comments)
   - Fully functional chatbot with all required features
   - Line-by-line comments explaining every concept
   - Demonstrates: classes, file I/O, API calls, error handling, conversation flow

2. **`requirements.txt`**
   - Python dependencies (anthropic, python-dotenv)
   - Students can install with: `pip install -r requirements.txt`

3. **`.env.example`**
   - Template for environment variables
   - Students copy this to `.env` and add their API key

4. **`.gitignore`**
   - Prevents committing secrets (.env file)
   - Best practice for API key security

### Documentation Files

5. **`README.md`** (7.7KB)
   - Complete setup instructions
   - Features overview
   - Troubleshooting guide
   - Customization ideas
   - Learning resources

6. **`STUDENT_WALKTHROUGH.md`** (13KB)
   - **Most important for teaching!**
   - Line-by-line explanation of the code
   - Explains WHY things work, not just WHAT they do
   - Covers: classes, imports, API calls, data structures
   - Includes common questions and next steps

7. **`QUICK_REFERENCE.md`** (6.5KB)
   - Cheat sheet for students while coding
   - Common patterns and code snippets
   - Debugging tips
   - Testing checklist

### Auto-Created

8. **`data/`** directory
   - Created automatically when the app runs
   - Stores `study_log.json` with user's study history

## Teaching Progression

### Week 9 - Dec 2: API Integration Lesson (CRITICAL)

**Before class**: Students should have:
- Python 3.8+ installed
- A text editor or IDE
- An Anthropic account (can be created in class)

**During class** (90 minutes):

**Part 1: Setup (20 min)**
1. Walk through getting an Anthropic API key
2. Show how to create `.env` file from `.env.example`
3. Install dependencies together: `pip install -r requirements.txt`

**Part 2: API Demo (30 min)**
1. Open `study_buddy.py` and navigate to the `call_claude()` method (line ~130)
2. Explain the anatomy of an API call:
   ```python
   message = self.client.messages.create(
       model="claude-3-5-sonnet-20241022",  # Which AI
       max_tokens=300,                       # How long
       system=system_prompt,                 # How to behave
       messages=[...]                        # What to ask
   )
   ```
3. Run the app and demonstrate a full interaction
4. Show `data/study_log.json` being created

**Part 3: Code Walkthrough (25 min)**
1. Use `STUDENT_WALKTHROUGH.md` as a guide
2. Focus on key concepts:
   - Why we use a class
   - How file I/O works
   - How the conversation loop works
3. Show error handling examples

**Part 4: Student Practice (15 min)**
1. Students run the app themselves
2. Test all 5 menu options
3. Verify their data is being saved

**Homework**:
- Read through `STUDENT_WALKTHROUGH.md`
- Make one small customization (change a message, add a feature)
- Create working API demo (copy and modify `call_claude()` method)

### Week 10 - Build Week

**Monday (Dec 8)**: Conversation Design
- Have students map out the conversation flow
- Reference: Lines 400-450 in `study_buddy.py` (the `run()` method)
- Exercise: Add a new menu option

**Tuesday (Dec 9)**: Architecture & Planning
- Explain how `StudyBuddy` class is organized
- Reference: The class structure and method organization
- Teams assign who builds what components

**Thursday (Dec 11)**: Integration & Testing
- Use the testing checklist in `QUICK_REFERENCE.md`
- Common debugging scenarios:
  - API key not found
  - File permission errors
  - Invalid JSON
- Office hours for troubleshooting

**Friday (Dec 12)**: Showcase Prep
- Have students prepare a 4-6 minute demo
- Suggested structure:
  1. Problem statement (30 sec)
  2. Live demo (3 min)
  3. Show the code (1 min)
  4. Challenges & learnings (1-2 min)

## Key Teaching Points

### 1. Why Classes?
Students often ask: "Why use a class instead of just functions?"

**Answer**:
- Classes group related data (`self.study_logs`) and functions together
- `self.` allows data to persist across method calls
- Makes code more organized and reusable

**Demo in code**: Show how `self.study_logs` is used in multiple methods

### 2. API Calls Aren't Magic
Break down the `call_claude()` method step by step:
1. It's just sending a request to a server (like visiting a URL)
2. We include our API key (like a password)
3. We send our question in a specific format (JSON)
4. We get back a response in a specific format
5. We extract the text we want

### 3. Error Handling is Critical
Show what happens WITHOUT error handling:
- Comment out the `try/except` in `call_claude()`
- Turn off WiFi
- Run the app - it crashes!

Show what happens WITH error handling:
- The app gives a friendly message and continues

**Lesson**: Always assume things can fail!

### 4. Data Persistence
Have students:
1. Run the app and log a study session
2. Quit the app
3. Run it again and view history

**Key insight**: Data saved to files persists between runs!

## Customization Exercises

Give students these challenges to extend their learning:

### Easy
- [ ] Change the Pomodoro session length to 30 minutes
- [ ] Add more encouraging messages
- [ ] Change the menu layout or colors

### Medium
- [ ] Add a "delete last entry" feature
- [ ] Track study streaks (consecutive days)
- [ ] Add subject categories (STEM, Languages, etc.)
- [ ] Export study history to CSV

### Advanced
- [ ] Add weekly/monthly statistics
- [ ] Implement study goals
- [ ] Add data visualization (charts with matplotlib)
- [ ] Create a web interface with Flask

## Common Student Struggles

### 1. "My API key doesn't work"
**Diagnose**:
- Is `.env` file in the root directory?
- Is it named `.env` (not `.env.txt` or `.env.example`)?
- Is the key copied correctly (no extra spaces)?
- Do they have API credits?

**Fix**: Show them `os.getenv()` and add a print statement to see what's being loaded

### 2. "My changes aren't saving"
**Diagnose**:
- Check if `data/` directory exists
- Check file permissions
- Look at `save_study_logs()` - is it being called?

**Fix**: Add print statements in `save_study_logs()` to verify it runs

### 3. "I don't understand self."
**Explain**:
```python
class Dog:
    def __init__(self, name):
        self.name = name  # Each dog has its OWN name

    def bark(self):
        print(f"{self.name} says woof!")  # Use the dog's name

# Create two dogs
dog1 = Dog("Rex")
dog2 = Dog("Buddy")

dog1.bark()  # "Rex says woof!"
dog2.bark()  # "Buddy says woof!"
```

`self` = "this specific object"

### 4. "The code is too long!"
**Reassure them**:
- ~200 lines are comments
- Break it into sections (imports, class, methods, main)
- Focus on understanding one method at a time
- Use `STUDENT_WALKTHROUGH.md` to guide them

## Assessment Rubric

### Functionality (40%)
- [ ] App runs without crashing
- [ ] All 5 menu options work
- [ ] API integration works
- [ ] Data persists between runs

### Code Quality (25%)
- [ ] Code is well-commented
- [ ] Proper error handling
- [ ] Follows Python style conventions
- [ ] Organized structure

### Understanding (20%)
- [ ] Can explain how the API call works
- [ ] Understands the conversation flow
- [ ] Can explain the class structure
- [ ] Knows how data is saved/loaded

### Presentation (15%)
- [ ] Clear demo of features
- [ ] Explains technical decisions
- [ ] Discusses challenges overcome
- [ ] Professional delivery

## Troubleshooting for Instructors

### Students can't install packages
```bash
# Create a virtual environment first
python3 -m venv venv
source venv/bin/activate  # Mac/Linux
# or
venv\Scripts\activate  # Windows

# Then install
pip install -r requirements.txt
```

### API rate limits
- Each student needs their own API key
- Free tier has limits - monitor usage
- Consider providing shared credits for testing

### Different Python versions
- Code requires Python 3.8+
- Check with: `python3 --version`
- Use f-strings (requires 3.6+)
- Use pathlib (requires 3.4+)

## Extension Projects

After students complete this, they can:

1. **Build another capstone project** using the same patterns:
   - Recipe Suggestion Helper
   - Workout Routine Builder
   - Daily Journal Companion

2. **Add a database** instead of JSON:
   - SQLite (built into Python)
   - PostgreSQL (requires setup)

3. **Create a web interface**:
   - Flask (simpler)
   - FastAPI (more modern)

4. **Deploy it**:
   - Heroku
   - Replit
   - DigitalOcean

## Additional Resources to Share

- **Anthropic Cookbook**: https://github.com/anthropics/anthropic-cookbook
- **Python Official Tutorial**: https://docs.python.org/3/tutorial/
- **Real Python**: https://realpython.com/ (excellent tutorials)
- **Python Discord**: Large community for help

## Quick Demo Script

When demonstrating to students:

```
1. "Let me show you what we're building..."
   - Run the app
   - Start a study session for "Python"
   - Log what was covered
   - View history
   - Get review suggestions

2. "Now let's look at how it works..."
   - Open study_buddy.py
   - Point out the main sections
   - Show the call_claude() method
   - Show the run() loop

3. "Here's what you'll do..."
   - Set up your environment
   - Get your API key
   - Run the code
   - Understand how it works
   - Customize it for your team's needs
```

## Questions?

This reference implementation covers all requirements from the capstone guide:
- ✅ 5 conversation intents (start, log, history, review, quit)
- ✅ CLI interface
- ✅ Claude API integration
- ✅ File-based storage (JSON)
- ✅ Basic error handling
- ✅ Encouraging messages
- ✅ Study session tracking

Students can use this as-is or adapt it. The extensive comments make it a great learning tool!

---

**Good luck with your capstone cohort! 🎓**
