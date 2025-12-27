#!/usr/bin/env python3
"""
Git Commit Message Generator - Because writing 'fixed stuff' is too much work.
"""

import random
import subprocess
import sys

# The art of commit messages: vague enough to be mysterious, specific enough to sound important
COMMIT_TYPES = [
    "feat", "fix", "docs", "style", "refactor", "test", "chore",
    "wip", "hotfix", "experiment", "magic", "oops", "temporary", "perf"
]

# Classic developer excuses disguised as commit messages
MESSAGES = [
    "Fix bug that only happens on Tuesdays during full moons",
    "Add feature that nobody asked for but seemed cool",
    "Refactor entire codebase because tabs vs spaces",
    "Update dependencies to latest breaking changes",
    "Remove code that was definitely not being used (probably)",
    "Fix typo in comment that only I will ever read",
    "Make it work (no idea how, but it does)",
    "Temporary fix for permanent problem",
    "Optimize by adding more cache layers",
    "Commit before weekend - pray it doesn't break"
]

# Because every commit needs drama
EMOJIS = ["✨", "🐛", "🚀", "🔥", "💩", "✅", "🚧", "📝", "🔧", "🎨", "⚡", "🔒"]

def get_git_status():
    """Check if we're even in a git repo. If not, commit to running away."""
    try:
        subprocess.run(["git", "status"], capture_output=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def generate_commit():
    """Generate a commit message that sounds professional but means nothing."""
    commit_type = random.choice(COMMIT_TYPES)
    message = random.choice(MESSAGES)
    emoji = random.choice(EMOJIS)
    
    # 50% chance to add scope because it looks fancy
    if random.random() > 0.5:
        scopes = ["api", "ui", "db", "auth", "config", "build", "deps", "tests"]
        scope = random.choice(scopes)
        return f"{commit_type}({scope}): {message} {emoji}"
    
    return f"{commit_type}: {message} {emoji}"

def main():
    """Main function - because every script needs one, apparently."""
    if not get_git_status():
        print("Error: Not in a git repo. Try 'git init' or running away.")
        sys.exit(1)
    
    commit_msg = generate_commit()
    print(f"\nYour generated commit message:\n\n{commit_msg}\n")
    
    # Ask if they want to use it (they probably should, their message was worse)
    response = input("Use this message? (y/N): ").strip().lower()
    
    if response == 'y':
        try:
            subprocess.run(["git", "commit", "-m", commit_msg], check=True)
            print("Commit created! Your laziness is now preserved in git history.")
        except subprocess.CalledProcessError:
            print("Commit failed. Maybe stage some files first? Just a thought.")
    else:
        print("Fine, write your own boring message then.")

if __name__ == "__main__":
    main()
