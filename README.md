# Study Buddy Chatbot 🎓

A conversational AI assistant that helps students stay focused using the Pomodoro technique, log their study sessions, and get personalized review suggestions powered by Claude AI.

## Features

- **Pomodoro Study Sessions**: 25-minute focused study blocks with break reminders
- **Study Logging**: Track what you study and when
- **Study History**: View all your past study sessions
- **AI-Powered Review Suggestions**: Get personalized recommendations based on your study history
- **Encouraging Messages**: Receive motivational messages from Claude AI

## What You'll Learn

This project demonstrates:
- ✅ **API Integration**: Making calls to Anthropic's Claude AI
- ✅ **File I/O**: Reading and writing JSON data to persist information
- ✅ **Conversation Design**: Building a simple but effective chatbot flow
- ✅ **Error Handling**: Gracefully handling API errors and invalid input
- ✅ **Prompt Engineering**: Crafting effective prompts for AI responses

## Requirements

- Python 3.8 or higher
- An Anthropic API key (free tier available at [console.anthropic.com](https://console.anthropic.com))

## Setup Instructions

### Step 1: Clone or Download This Project

```bash
# If you have git:
git clone <repository-url>
cd jtc_capstone

# Or download and extract the ZIP file, then navigate to the folder
```

### Step 2: Create a Virtual Environment (Recommended)

A virtual environment keeps your project dependencies isolated.

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
# On Mac/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

You should see `(venv)` appear in your terminal prompt.

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `anthropic` - The Claude AI SDK
- `python-dotenv` - For loading environment variables

### Step 4: Set Up Your API Key

1. **Get an API key**:
   - Go to [console.anthropic.com](https://console.anthropic.com)
   - Sign up or log in
   - Navigate to "API Keys"
   - Create a new API key and copy it

2. **Create your `.env` file**:
   ```bash
   # Copy the example file
   cp .env.example .env
   ```

3. **Edit `.env` and add your key**:
   ```
   ANTHROPIC_API_KEY=sk-ant-your-actual-key-here
   ```

   **⚠️ IMPORTANT**: Never commit your `.env` file to git! It's already in `.gitignore`.

### Step 5: Run the Application

```bash
python3 study_buddy.py
```

## How to Use

When you run the application, you'll see a menu with 5 options:

### 1. Start a Study Session
- Choose option 1
- Enter the subject you're studying (e.g., "Math", "Python Programming")
- The app will:
  - Start a 25-minute Pomodoro timer (3 seconds in demo mode)
  - Give you an AI-generated encouraging message
  - Notify you when time's up
  - Ask if you want to log what you covered

### 2. Log a Study Session
- Choose option 2
- Enter the subject and what you covered
- The app will save this to `data/study_log.json`
- You'll see how many times you've studied this subject

### 3. View Study History
- Choose option 3
- See all your logged study sessions with dates and times

### 4. Get Review Suggestions
- Choose option 4
- Claude AI will analyze your study history
- You'll receive personalized suggestions on what to review

### 5. Quit
- Choose option 5 to exit

## File Structure

```
jtc_capstone/
├── study_buddy.py          # Main application (extensively commented!)
├── requirements.txt        # Python dependencies
├── .env.example           # Example environment variables file
├── .env                   # Your actual API key (DO NOT COMMIT!)
├── .gitignore            # Files to ignore in git
├── README.md             # This file
└── data/                 # Created automatically
    └── study_log.json    # Your study history (created when you log sessions)
```

## Code Walkthrough

The `study_buddy.py` file is organized into clear sections:

### 1. Imports (Lines 1-30)
- All the libraries we need are imported at the top
- Each import has a comment explaining what it's for

### 2. StudyBuddy Class (Lines 40+)
- `__init__()`: Sets up the chatbot, loads data, initializes Claude client
- **File I/O Methods**: `load_study_logs()`, `save_study_logs()`
- **AI Methods**: `call_claude()`, `get_encouragement()`
- **Feature Methods**: `start_study_session()`, `log_study_session()`, etc.
- `run()`: The main conversation loop

### 3. Main Entry Point (Bottom)
- The `main()` function that starts everything
- Error handling for graceful exits

## Understanding the Code

### How API Calls Work

```python
# This is how we call Claude AI
message = self.client.messages.create(
    model="claude-3-5-sonnet-20241022",  # Which AI model to use
    max_tokens=300,                       # Maximum response length
    system=system_prompt,                 # Instructions for how to behave
    messages=[{
        "role": "user",
        "content": prompt                 # What we're asking
    }]
)
```

### How Data is Stored

Study sessions are saved as JSON in `data/study_log.json`:

```json
[
  {
    "subject": "Python Programming",
    "what_covered": "Functions and loops",
    "date": "2025-12-01",
    "time": "14:30",
    "timestamp": "2025-12-01T14:30:00"
  }
]
```

### Conversation Flow

```
Welcome Screen
     ↓
Main Menu (loop until quit)
     ↓
User selects option (1-5)
     ↓
Execute corresponding method
     ↓
Back to Main Menu
```

## Customization Ideas

Want to extend this project? Try:

1. **Longer/Shorter Sessions**: Change `self.session_length` in `__init__()`
2. **More Statistics**: Add weekly/monthly study reports
3. **Subject Categories**: Group subjects (e.g., STEM, Languages, etc.)
4. **Study Streaks**: Track consecutive days of studying
5. **Export Feature**: Allow exporting study history to CSV
6. **Better UI**: Add colors using the `colorama` library
7. **Study Goals**: Set and track daily/weekly study goals

## Troubleshooting

### "ANTHROPIC_API_KEY not found"
- Make sure you created a `.env` file (not just `.env.example`)
- Check that your API key is correctly pasted in the `.env` file

### "Error calling Claude API"
- Check your internet connection
- Verify your API key is valid
- Make sure you have API credits available

### "ModuleNotFoundError"
- Make sure you activated your virtual environment
- Run `pip install -r requirements.txt` again

### Data not saving
- Check that the `data/` directory was created
- Make sure you have write permissions in the project folder

## Learning Resources

- **Anthropic API Docs**: https://docs.anthropic.com/
- **Python JSON Tutorial**: https://docs.python.org/3/library/json.html
- **Python datetime**: https://docs.python.org/3/library/datetime.html
- **Virtual Environments**: https://docs.python.org/3/tutorial/venv.html

## Project Complexity: 2/10 (Beginner-Friendly)

This project is designed for beginners and focuses on:
- ✅ Simple, clear code with extensive comments
- ✅ No complex algorithms or data structures
- ✅ File-based storage (no database required)
- ✅ One API (Claude AI)
- ✅ CLI interface (no web framework needed)

## Next Steps

After completing this project, you could explore:
1. Building the other capstone projects (Recipe Helper, Workout Builder, Journal Companion)
2. Adding a web interface with Flask or FastAPI
3. Implementing a database (SQLite, PostgreSQL)
4. Creating a mobile app version
5. Adding speech recognition for hands-free logging

## Support

If you run into issues:
1. Read the error message carefully
2. Check the Troubleshooting section above
3. Review the comments in `study_buddy.py`
4. Ask your instructor or teammates

## License

This project is for educational purposes as part of the JTC AI Engineering Capstone.

---

**Happy Studying! 📚✨**
