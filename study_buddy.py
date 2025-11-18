"""
Study Buddy Chatbot
====================
A conversational AI assistant that helps students stay focused using the Pomodoro technique,
log their study sessions, and get personalized review suggestions.

Key Features:
- 25-minute Pomodoro study sessions with break reminders
- Study session logging (saves what you studied and when)
- Review suggestions based on your study history
- AI-powered encouragement messages

Author: JTC Capstone Team
Date: 2025
"""

# ============================================================================
# IMPORTS - Libraries we need for this application
# ============================================================================

import os  # For file and directory operations
import json  # For reading/writing JSON data
from datetime import datetime, timedelta  # For handling dates and times
from pathlib import Path  # For easier file path handling
import time  # For the Pomodoro timer
from typing import List, Dict  # For type hints (makes code clearer)

# Load environment variables from .env file (where we store our API key)
from dotenv import load_dotenv

# Anthropic SDK for calling Claude AI
from anthropic import Anthropic

# Load environment variables from .env file
load_dotenv()


# ============================================================================
# STUDYBUDDY CLASS - Main application logic
# ============================================================================

class StudyBuddy:
    """
    The main Study Buddy chatbot class.

    This class handles all the core functionality:
    - Managing study sessions
    - Logging study data
    - Calling the Claude AI API
    - Providing review suggestions
    """

    def __init__(self):
        """
        Initialize the Study Buddy chatbot.
        This runs when we create a new StudyBuddy object.
        """

        # ========================================
        # 1. Set up the data directory
        # ========================================
        # Path where we'll store study logs
        # Path creates a path object that works on any operating system
        self.data_dir = Path("data")

        # Create the data directory if it doesn't exist
        # exist_ok=True means "don't error if it already exists"
        self.data_dir.mkdir(exist_ok=True)

        # The specific file where we'll save study sessions
        self.study_log_file = self.data_dir / "study_log.json"

        # ========================================
        # 2. Set up the Claude AI client
        # ========================================
        # Get the API key from environment variables
        api_key = os.getenv("ANTHROPIC_API_KEY")

        # Check if the API key exists
        if not api_key:
            print("ERROR: ANTHROPIC_API_KEY not found in environment variables!")
            print("Please create a .env file with your API key.")
            exit(1)  # Exit the program with error code

        # Create the Anthropic client that we'll use to call Claude
        self.client = Anthropic(api_key=api_key)

        # ========================================
        # 3. Set up study session defaults
        # ========================================
        # Pomodoro session length in seconds (25 minutes = 1500 seconds)
        # For testing, you can reduce this to 60 seconds
        self.session_length = 1500  # 25 minutes

        # Break length in seconds (5 minutes = 300 seconds)
        self.break_length = 300  # 5 minutes

        # Load existing study logs from file (if any)
        self.study_logs = self.load_study_logs()


    # ========================================
    # FILE I/O METHODS - Load and save data
    # ========================================

    def load_study_logs(self) -> List[Dict]:
        """
        Load study logs from the JSON file.

        Returns:
            List of study log dictionaries, or empty list if file doesn't exist
        """
        # Check if the study log file exists
        if self.study_log_file.exists():
            # Open the file and read it
            with open(self.study_log_file, 'r') as f:
                # json.load() converts JSON text into Python objects
                return json.load(f)
        else:
            # If file doesn't exist, return an empty list
            return []


    def save_study_logs(self):
        """
        Save study logs to the JSON file.
        This preserves the data between sessions.
        """
        # Open the file in write mode
        with open(self.study_log_file, 'w') as f:
            # json.dump() converts Python objects to JSON and writes to file
            # indent=2 makes the JSON file human-readable with nice formatting
            json.dump(self.study_logs, f, indent=2)


    # ========================================
    # AI INTERACTION METHODS
    # ========================================

    def call_claude(self, prompt: str, system_prompt: str = "") -> str:
        """
        Call the Claude AI API to get a response.

        Args:
            prompt: The user's message or question
            system_prompt: Instructions for how Claude should behave

        Returns:
            Claude's response as a string
        """
        try:
            # Call the Claude API
            # We're using Claude 3.5 Sonnet, which is good for conversations
            message = self.client.messages.create(
                model="claude-3-haiku-20240307",  # The AI model to use
                max_tokens=300,  # Maximum length of response (keep it short)
                system=system_prompt,  # How Claude should behave
                messages=[
                    {
                        "role": "user",  # We are the user
                        "content": prompt  # What we're asking
                    }
                ]
            )

            # Extract the text from Claude's response
            # message.content is a list, we take the first item and get its text
            return message.content[0].text

        except Exception as e:
            # If something goes wrong (no internet, API error, etc.)
            # Print the error and return a fallback message
            print(f"Error calling Claude API: {e}")
            return "I'm having trouble connecting right now. Let's keep going!"


    def get_encouragement(self, subject: str = "") -> str:
        """
        Get an encouraging message from Claude AI.

        Args:
            subject: The subject the student is studying (optional)

        Returns:
            An encouraging message
        """
        # Create a prompt for Claude
        if subject:
            prompt = f"Give me a short, friendly, encouraging message (1-2 sentences) for a student studying {subject}."
        else:
            prompt = "Give me a short, friendly, encouraging message (1-2 sentences) for a student about to study."

        # System prompt tells Claude how to behave
        system_prompt = "You are a supportive study buddy. Keep messages brief, positive, and motivating."

        # Call Claude and get the response
        return self.call_claude(prompt, system_prompt)


    # ========================================
    # CORE FEATURE METHODS
    # ========================================

    def start_study_session(self, subject: str):
        """
        Start a Pomodoro study session.

        Args:
            subject: What the student is studying
        """
        # Display starting message
        print(f"\n🎯 Great! Let's do a 25-minute focus session on {subject}.")
        print("I'll check in when time's up. Good luck!\n")

        # Get an encouraging message from Claude
        encouragement = self.get_encouragement(subject)
        print(f"💡 {encouragement}\n")

        # Start the timer
        print("Timer started... ", end="", flush=True)

        # For demo purposes, we'll do a short countdown
        # In production, you'd wait the full 25 minutes
        # time.sleep(self.session_length)  # Uncomment this for real 25-minute timer

        # FOR TESTING: Just wait 3 seconds instead of 25 minutes
        time.sleep(3)

        print("Time's up! ⏰\n")

        # Suggest a break
        self.suggest_break(subject)


    def suggest_break(self, subject: str):
        """
        Suggest taking a break after a study session.

        Args:
            subject: What the student just studied
        """
        print("Nice work! Time for a 5-minute break. 🧘")
        print("\nWant to log what you covered? (yes/no): ", end="")

        # Get user input
        response = input().strip().lower()

        # If they want to log, ask what they covered
        if response in ['yes', 'y']:
            print(f"What did you cover in {subject}? ", end="")
            what_covered = input().strip()

            # Log the study session
            self.log_study_session(subject, what_covered)
        else:
            print("No problem! Take your break. 😊")


    def log_study_session(self, subject: str, what_covered: str):
        """
        Log a completed study session.

        Args:
            subject: The subject studied
            what_covered: What topics/material were covered
        """
        # Create a study log entry
        log_entry = {
            "subject": subject,
            "what_covered": what_covered,
            "date": datetime.now().strftime("%Y-%m-%d"),  # Today's date
            "time": datetime.now().strftime("%H:%M"),     # Current time
            "timestamp": datetime.now().isoformat()       # Full timestamp for sorting
        }

        # Add to our list of logs
        self.study_logs.append(log_entry)

        # Save to file
        self.save_study_logs()

        # Count how many times they've studied this subject
        subject_count = sum(1 for log in self.study_logs if log["subject"].lower() == subject.lower())

        # Give feedback
        print(f"\n✅ Logged! You've studied {subject} {subject_count} time(s).")

        # Count total sessions this week
        week_count = self.count_sessions_this_week()
        print(f"📊 Total study sessions this week: {week_count}")
        print("\nKeep up the great work! 🌟\n")


    def count_sessions_this_week(self) -> int:
        """
        Count how many study sessions happened this week.

        Returns:
            Number of sessions this week
        """
        # Get today's date
        today = datetime.now()

        # Calculate the start of this week (Monday)
        # weekday() returns 0 for Monday, 6 for Sunday
        week_start = today - timedelta(days=today.weekday())

        # Count sessions that happened on or after the start of the week
        count = 0
        for log in self.study_logs:
            # Parse the timestamp from the log
            log_date = datetime.fromisoformat(log["timestamp"])

            # Check if it's this week
            if log_date >= week_start:
                count += 1

        return count


    def view_study_history(self):
        """
        Display the study history to the user.
        """
        # Check if there are any logs
        if not self.study_logs:
            print("\n📝 No study sessions logged yet. Start studying to build your history!\n")
            return

        # Display header
        print("\n" + "=" * 60)
        print("📚 YOUR STUDY HISTORY")
        print("=" * 60 + "\n")

        # Display each log entry
        # We use enumerate to get both the index (i) and the item (log)
        for i, log in enumerate(self.study_logs, 1):  # Start counting from 1
            print(f"{i}. {log['subject']} - {log['date']} at {log['time']}")
            print(f"   Covered: {log['what_covered']}")
            print()  # Blank line for spacing

        print("=" * 60 + "\n")


    def get_review_suggestions(self):
        """
        Get AI-powered suggestions for what to review based on study history.
        """
        # Check if there are any logs
        if not self.study_logs:
            print("\n💡 You haven't logged any study sessions yet!")
            print("Start studying and logging to get personalized review suggestions.\n")
            return

        # Create a summary of what they've studied
        # This will be sent to Claude
        study_summary = self.create_study_summary()

        # Create a prompt for Claude
        prompt = f"""Based on this study history, suggest what the student should review today.
Keep your suggestion brief (2-3 sentences) and specific.

Study history:
{study_summary}
"""

        system_prompt = """You are a helpful study advisor.
Recommend reviewing older topics to prevent forgetting, and reinforce recent difficult topics.
Be specific and encouraging."""

        # Get suggestion from Claude
        print("\n🤔 Let me think about what you should review...\n")
        suggestion = self.call_claude(prompt, system_prompt)

        print("💡 Review Suggestion:")
        print(suggestion)
        print()


    def create_study_summary(self) -> str:
        """
        Create a text summary of study history for Claude to analyze.

        Returns:
            A formatted string summarizing study sessions
        """
        # Group logs by subject
        subject_logs = {}
        for log in self.study_logs:
            subject = log["subject"]
            if subject not in subject_logs:
                subject_logs[subject] = []
            subject_logs[subject].append(log)

        # Create summary text
        summary_parts = []
        for subject, logs in subject_logs.items():
            # Get the most recent log for this subject
            most_recent = max(logs, key=lambda x: x["timestamp"])

            # Create a line in the summary
            summary_parts.append(
                f"- {subject}: studied {len(logs)} time(s), "
                f"last on {most_recent['date']} (covered: {most_recent['what_covered']})"
            )

        return "\n".join(summary_parts)


    # ========================================
    # MAIN CONVERSATION LOOP
    # ========================================

    def run(self):
        """
        Main conversation loop - this is where the chatbot interacts with the user.
        """
        # Display welcome message
        print("\n" + "=" * 60)
        print("🎓 STUDY BUDDY - Your AI Study Assistant")
        print("=" * 60)
        print("\nI can help you:")
        print("  1. Start a focused study session (Pomodoro)")
        print("  2. Log what you studied")
        print("  3. View your study history")
        print("  4. Get review suggestions")
        print("  5. Quit")
        print("\n" + "=" * 60 + "\n")

        # Main loop - keeps running until user quits
        while True:
            # Display menu
            print("What would you like to do?")
            print("  [1] Start study session")
            print("  [2] Log a study session")
            print("  [3] View study history")
            print("  [4] Get review suggestions")
            print("  [5] Quit")
            print("\nEnter your choice (1-5): ", end="")

            # Get user input
            choice = input().strip()

            # Handle user's choice
            if choice == "1":
                # Start a study session
                print("\nWhat subject are you studying? ", end="")
                subject = input().strip()

                if subject:
                    self.start_study_session(subject)
                else:
                    print("Please enter a subject name.\n")

            elif choice == "2":
                # Log a study session
                print("\nWhat subject did you study? ", end="")
                subject = input().strip()

                print("What did you cover? ", end="")
                what_covered = input().strip()

                if subject and what_covered:
                    self.log_study_session(subject, what_covered)
                else:
                    print("Please provide both subject and what you covered.\n")

            elif choice == "3":
                # View study history
                self.view_study_history()

            elif choice == "4":
                # Get review suggestions
                self.get_review_suggestions()

            elif choice == "5":
                # Quit the application
                print("\n👋 Great work today! Keep studying and see you next time!\n")
                break  # Exit the while loop

            else:
                # Invalid input - error handling!
                print("\n❌ Sorry, I didn't understand that.")
                print("Please enter a number from 1 to 5.\n")


# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

def main():
    """
    Main function - this runs when you execute the script.
    """
    try:
        # Create a StudyBuddy instance
        buddy = StudyBuddy()

        # Run the main conversation loop
        buddy.run()

    except KeyboardInterrupt:
        # Handle Ctrl+C gracefully
        print("\n\n👋 Interrupted. See you next time!\n")
    except Exception as e:
        # Handle any unexpected errors
        print(f"\n❌ An error occurred: {e}")
        print("Please check your setup and try again.\n")


# This special check means "only run main() if this file is being run directly"
# (not if it's being imported by another file)
if __name__ == "__main__":
    main()
