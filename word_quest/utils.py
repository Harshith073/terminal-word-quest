"""
Utility functions for the word puzzle game
"""

import os
import sys
from typing import List, Tuple


def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_banner():
    """Print the game banner"""
    banner = """
    ╔═══════════════════════════════════════════════╗
    ║     TERMINAL WORD QUEST - PUZZLE GAME         ║
    ║          Guess the Hidden Word!               ║
    ╚═══════════════════════════════════════════════╝
    """
    print(banner)


def print_colored(text: str, color: str = "reset"):
    """Print colored text to terminal"""
    colors = {
        "reset": "\033[0m",
        "green": "\033[92m",
        "yellow": "\033[93m",
        "red": "\033[91m",
        "blue": "\033[94m",
        "cyan": "\033[96m",
        "magenta": "\033[95m",
        "bold": "\033[1m",
    }

    color_code = colors.get(color, colors["reset"])
    print(f"{color_code}{text}{colors['reset']}")


def format_time(seconds: float) -> str:
    """Format time in seconds to MM:SS format"""
    minutes = int(seconds // 60)
    secs = int(seconds % 60)
    return f"{minutes:02d}:{secs:02d}"


def get_letter_feedback(guess: str, target: str) -> List[Tuple[str, str]]:
    """
    Get feedback for each letter in the guess compared to target.
    Returns list of (letter, status) tuples where status is:
    - 'correct': letter is in the right position (green)
    - 'present': letter is in the word but wrong position (yellow)
    - 'absent': letter is not in the word (gray)
    """
    feedback = []
    target_chars = list(target.lower())
    guess_chars = list(guess.lower())

    # First pass: mark correct positions
    for i, char in enumerate(guess_chars):
        if char == target_chars[i]:
            feedback.append((char, 'correct'))
            target_chars[i] = None  # Mark as used
        else:
            feedback.append((char, None))  # Placeholder

    # Second pass: mark present letters
    for i, (char, status) in enumerate(feedback):
        if status is None:
            if char in target_chars:
                feedback[i] = (char, 'present')
                target_chars[target_chars.index(char)] = None  # Mark as used
            else:
                feedback[i] = (char, 'absent')

    return feedback


def display_guess_feedback(guess: str, target: str):
    """Display colored feedback for a guess"""
    feedback = get_letter_feedback(guess, target)

    # Display with colors
    output = ""
    for char, status in feedback:
        if status == 'correct':
            output += f"\033[42m\033[1m {char.upper()} \033[0m "
        elif status == 'present':
            output += f"\033[43m\033[1m {char.upper()} \033[0m "
        else:  # absent
            output += f"\033[47m\033[30m\033[1m {char.upper()} \033[0m "

    print(output)


def validate_input(user_input: str, word_length: int) -> Tuple[bool, str]:
    """
    Validate user input
    Returns (is_valid, error_message)
    """
    if not user_input:
        return False, "Please enter a word"

    if not user_input.isalpha():
        return False, "Please enter only letters"

    if len(user_input) != word_length:
        return False, f"Word must be {word_length} letters long"

    return True, ""


def print_help():
    """Print help information"""
    help_text = """
    HOW TO PLAY:
    ============

    - You need to guess the hidden word
    - After each guess, you'll see colored hints:

      🟢 GREEN  = Letter is correct and in the right position
      🟡 YELLOW = Letter is in the word but in the wrong position
      ⚪ GRAY   = Letter is not in the word

    - You have a limited number of attempts based on difficulty
    - The faster you guess, the higher your score!

    DIFFICULTY LEVELS:
    =================
    - EASY:   Short words (3-5 letters), 8 attempts
    - MEDIUM: Medium words (6-8 letters), 10 attempts
    - HARD:   Long words (9+ letters), 12 attempts

    SCORING:
    ========
    - Base score for winning
    - Bonus points for remaining attempts
    - Time bonus for quick solutions
    - Difficulty multiplier

    Press Enter to continue...
    """
    print(help_text)
    input()
