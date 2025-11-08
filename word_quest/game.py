"""
Core game logic for Terminal Word Quest
"""

import os
from typing import Optional, List
from word_quest.words import WordManager, Difficulty
from word_quest.scoring import ScoreCalculator, GameTimer
from word_quest.leaderboard import Leaderboard
from word_quest.utils import (
    clear_screen, print_banner, print_colored,
    format_time, display_guess_feedback, validate_input
)


class WordGame:
    """Main game class that handles game flow and logic"""

    def __init__(self, data_dir: str = "data", db_path: str = "leaderboard.db"):
        """
        Initialize the game

        Args:
            data_dir: Directory containing word files
            db_path: Path to leaderboard database
        """
        self.word_manager = WordManager(data_dir)
        self.leaderboard = Leaderboard(db_path)
        self.score_calculator = ScoreCalculator()

        # Game state
        self.current_word: Optional[str] = None
        self.difficulty: Optional[Difficulty] = None
        self.max_attempts: int = 0
        self.attempts_used: int = 0
        self.guesses: List[str] = []
        self.timer = GameTimer()
        self.hints_used: int = 0
        self.available_hints: List[str] = []
        self.player_name: Optional[str] = None
        self.game_won: bool = False

    def start_new_game(self, difficulty: Difficulty, player_name: str):
        """
        Start a new game

        Args:
            difficulty: The difficulty level
            player_name: Name of the player
        """
        self.difficulty = difficulty
        self.player_name = player_name
        self.current_word = self.word_manager.get_random_word(difficulty)

        if not self.current_word:
            print_colored("Error: No words available for this difficulty!", "red")
            return False

        self.max_attempts = self.word_manager.get_attempts_for_difficulty(difficulty)
        self.attempts_used = 0
        self.guesses = []
        self.hints_used = 0
        self.game_won = False
        self.available_hints = self.word_manager.get_hints_for_word(
            self.current_word,
            difficulty
        )

        self.timer.reset()
        self.timer.start()

        return True

    def display_game_state(self):
        """Display current game state"""
        clear_screen()
        print_banner()

        # Game info
        print(f"\nPlayer: {self.player_name}")
        print(f"Difficulty: {self.difficulty.value.upper()}")
        print(f"Attempts: {self.attempts_used}/{self.max_attempts}")
        print(f"Time: {format_time(self.timer.get_elapsed_time())}")
        print(f"Word Length: {len(self.current_word)} letters")
        print("\n" + "="*50)

        # Previous guesses
        if self.guesses:
            print("\nYour guesses:")
            for i, guess in enumerate(self.guesses, 1):
                print(f"\n{i}. ", end="")
                display_guess_feedback(guess, self.current_word)
        else:
            print("\nNo guesses yet. Start guessing!")

        print("\n" + "="*50)

    def show_hint(self):
        """Show a hint to the player"""
        if self.hints_used >= len(self.available_hints):
            print_colored("\nNo more hints available!", "yellow")
            return

        hint = self.available_hints[self.hints_used]
        self.hints_used += 1

        print_colored(f"\nHint #{self.hints_used}: {hint}", "cyan")

    def make_guess(self, guess: str) -> bool:
        """
        Process a guess

        Args:
            guess: The player's guess

        Returns:
            True if guess is correct, False otherwise
        """
        # Validate input
        is_valid, error_msg = validate_input(guess, len(self.current_word))
        if not is_valid:
            print_colored(f"\nInvalid input: {error_msg}", "red")
            input("\nPress Enter to continue...")
            return False

        # Add to guesses
        self.guesses.append(guess)
        self.attempts_used += 1

        # Check if correct
        if guess.lower() == self.current_word.lower():
            self.game_won = True
            self.timer.stop()
            return True

        return False

    def is_game_over(self) -> bool:
        """Check if the game is over"""
        return self.game_won or self.attempts_used >= self.max_attempts

    def calculate_final_score(self) -> dict:
        """Calculate and return the final score"""
        if not self.game_won:
            return {
                "base_score": 0,
                "attempts_bonus": 0,
                "time_bonus": 0,
                "hint_penalty": 0,
                "total_score": 0
            }

        return self.score_calculator.calculate_score(
            difficulty=self.difficulty,
            attempts_used=self.attempts_used,
            max_attempts=self.max_attempts,
            time_taken=self.timer.get_elapsed_time(),
            hints_used=self.hints_used
        )

    def save_score(self, score_data: dict):
        """Save the score to the leaderboard"""
        if self.game_won and self.player_name:
            self.leaderboard.add_score(
                player_name=self.player_name,
                difficulty=self.difficulty,
                score=score_data['total_score'],
                time_taken=self.timer.get_elapsed_time(),
                attempts_used=self.attempts_used,
                word_length=len(self.current_word)
            )

    def display_game_result(self):
        """Display the game result"""
        clear_screen()
        print_banner()

        if self.game_won:
            print_colored("\n🎉 CONGRATULATIONS! YOU WON! 🎉\n", "green")
            print_colored(f"The word was: {self.current_word.upper()}", "bold")
            print(f"\nAttempts used: {self.attempts_used}/{self.max_attempts}")
            print(f"Time taken: {format_time(self.timer.get_elapsed_time())}")
            print(f"Hints used: {self.hints_used}")

            # Calculate and display score
            score_data = self.calculate_final_score()
            print(self.score_calculator.format_score_breakdown(score_data))

            # Save score
            self.save_score(score_data)

        else:
            print_colored("\n😔 GAME OVER! 😔\n", "red")
            print_colored(f"The word was: {self.current_word.upper()}", "bold")
            print(f"\nYou used all {self.max_attempts} attempts.")
            print_colored("\nBetter luck next time!", "yellow")

        input("\nPress Enter to continue...")

    def play_round(self):
        """Play a single round of the game"""
        while not self.is_game_over():
            self.display_game_state()

            # Get user input
            print("\nOptions:")
            print("  [Enter your guess]")
            print("  'hint' - Get a hint (score penalty)")
            print("  'quit' - Quit current game")

            user_input = input("\nYour choice: ").strip().lower()

            if user_input == 'quit':
                confirm = input("Are you sure you want to quit? (y/n): ").strip().lower()
                if confirm == 'y':
                    print_colored("\nGame abandoned!", "yellow")
                    input("\nPress Enter to continue...")
                    return

            elif user_input == 'hint':
                self.show_hint()
                input("\nPress Enter to continue...")

            elif user_input:
                if self.make_guess(user_input):
                    # Player won!
                    break

                if not self.is_game_over():
                    if user_input.lower() != self.current_word.lower():
                        print_colored("\nNot quite! Try again.", "yellow")
                        input("\nPress Enter to continue...")

        # Display results
        self.display_game_result()


class GameMenu:
    """Handles the game menu and navigation"""

    def __init__(self, game: WordGame):
        """Initialize the menu with a game instance"""
        self.game = game
        self.player_name: Optional[str] = None

    def get_player_name(self) -> str:
        """Get player name from input"""
        if self.player_name:
            use_same = input(f"\nPlay as '{self.player_name}'? (y/n): ").strip().lower()
            if use_same == 'y':
                return self.player_name

        while True:
            name = input("\nEnter your name: ").strip()
            if name and name.isalnum():
                self.player_name = name
                return name
            print_colored("Please enter a valid name (letters and numbers only)", "red")

    def select_difficulty(self) -> Optional[Difficulty]:
        """Let player select difficulty"""
        clear_screen()
        print_banner()

        print("\nSELECT DIFFICULTY:")
        print("="*50)
        print("1. EASY   - Short words, 8 attempts")
        print("2. MEDIUM - Medium words, 10 attempts")
        print("3. HARD   - Long words, 12 attempts")
        print("0. Back to main menu")
        print("="*50)

        choice = input("\nYour choice: ").strip()

        difficulty_map = {
            '1': Difficulty.EASY,
            '2': Difficulty.MEDIUM,
            '3': Difficulty.HARD
        }

        return difficulty_map.get(choice)

    def show_main_menu(self) -> str:
        """Display main menu and get user choice"""
        clear_screen()
        print_banner()

        print("\nMAIN MENU:")
        print("="*50)
        print("1. Play Game")
        print("2. View Leaderboard")
        print("3. View My Stats")
        print("4. How to Play")
        print("5. Exit")
        print("="*50)

        return input("\nYour choice: ").strip()

    def run(self):
        """Run the main game loop"""
        while True:
            choice = self.show_main_menu()

            if choice == '1':
                # Play game
                player_name = self.get_player_name()
                difficulty = self.select_difficulty()

                if difficulty:
                    if self.game.start_new_game(difficulty, player_name):
                        self.game.play_round()

            elif choice == '2':
                # View leaderboard
                self.show_leaderboard_menu()

            elif choice == '3':
                # View player stats
                if not self.player_name:
                    self.player_name = self.get_player_name()
                clear_screen()
                print_banner()
                self.game.leaderboard.display_player_stats(self.player_name)
                input("\nPress Enter to continue...")

            elif choice == '4':
                # How to play
                self.show_help()

            elif choice == '5':
                # Exit
                clear_screen()
                print_colored("\nThanks for playing Terminal Word Quest!", "cyan")
                print_colored("Goodbye! 👋\n", "yellow")
                break

            else:
                print_colored("\nInvalid choice. Please try again.", "red")
                input("\nPress Enter to continue...")

    def show_leaderboard_menu(self):
        """Show leaderboard submenu"""
        clear_screen()
        print_banner()

        print("\nLEADERBOARD OPTIONS:")
        print("="*50)
        print("1. All Difficulties")
        print("2. Easy")
        print("3. Medium")
        print("4. Hard")
        print("0. Back")
        print("="*50)

        choice = input("\nYour choice: ").strip()

        clear_screen()
        print_banner()

        if choice == '1':
            self.game.leaderboard.display_leaderboard(limit=15)
        elif choice == '2':
            self.game.leaderboard.display_leaderboard(Difficulty.EASY, limit=10)
        elif choice == '3':
            self.game.leaderboard.display_leaderboard(Difficulty.MEDIUM, limit=10)
        elif choice == '4':
            self.game.leaderboard.display_leaderboard(Difficulty.HARD, limit=10)

        if choice in ['1', '2', '3', '4']:
            input("\nPress Enter to continue...")

    def show_help(self):
        """Display help information"""
        clear_screen()
        print_banner()

        help_text = """
HOW TO PLAY:
============

OBJECTIVE:
Guess the hidden word within the allowed number of attempts.

GAMEPLAY:
- Each game, a word is randomly selected based on your chosen difficulty
- You have a limited number of attempts to guess the word
- After each guess, you'll see colored feedback:

  🟢 GREEN  = Letter is correct and in the right position
  🟡 YELLOW = Letter is in the word but wrong position
  ⚪ GRAY   = Letter is not in the word

HINTS:
- You can request hints during the game
- Each hint costs points from your final score
- Use hints wisely!

DIFFICULTY LEVELS:
==================
EASY:   3-5 letter words, 8 attempts, basic hints
MEDIUM: 6-8 letter words, 10 attempts, moderate hints
HARD:   9+ letter words, 12 attempts, minimal hints

SCORING:
========
Your score is calculated based on:
✓ Base score (varies by difficulty)
✓ Bonus for remaining attempts
✓ Time bonus for quick solutions
✗ Penalty for using hints

The faster you solve and fewer attempts you use, the higher your score!

TIPS:
=====
• Start with common vowels (A, E, I, O, U)
• Pay attention to letter positions
• Use the elimination strategy
• Don't waste hints on obvious clues

Good luck and have fun! 🎮
"""
        print(help_text)
        input("\nPress Enter to continue...")
