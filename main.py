#!/usr/bin/env python3
"""
Terminal Word Quest - A command-line word puzzle game

Entry point for the game application.
"""

import os
import sys

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from word_quest.game import WordGame, GameMenu
from word_quest.utils import print_colored


def main():
    """Main entry point for the game"""
    try:
        # Set up paths
        script_dir = os.path.dirname(os.path.abspath(__file__))
        data_dir = os.path.join(script_dir, "data")
        db_path = os.path.join(script_dir, "leaderboard.db")

        # Check if data directory exists
        if not os.path.exists(data_dir):
            print_colored(
                f"Error: Data directory not found at {data_dir}",
                "red"
            )
            print("Please ensure the 'data' folder with word lists exists.")
            sys.exit(1)

        # Initialize game
        game = WordGame(data_dir=data_dir, db_path=db_path)

        # Create and run menu
        menu = GameMenu(game)
        menu.run()

    except KeyboardInterrupt:
        print_colored("\n\nGame interrupted by user. Goodbye! 👋\n", "yellow")
        sys.exit(0)
    except Exception as e:
        print_colored(f"\nAn unexpected error occurred: {e}", "red")
        print("\nPlease report this issue if it persists.")
        sys.exit(1)


if __name__ == "__main__":
    main()
