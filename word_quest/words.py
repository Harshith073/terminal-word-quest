"""
Word management and loading system
"""

import os
import random
from typing import List, Optional
from enum import Enum


class Difficulty(Enum):
    """Game difficulty levels"""
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class WordManager:
    """Manages word lists and word selection"""

    def __init__(self, data_dir: str = "data"):
        """
        Initialize the word manager

        Args:
            data_dir: Directory containing word list files
        """
        self.data_dir = data_dir
        self.word_lists = {
            Difficulty.EASY: [],
            Difficulty.MEDIUM: [],
            Difficulty.HARD: []
        }
        self.load_words()

    def load_words(self):
        """Load words from text files"""
        difficulty_files = {
            Difficulty.EASY: "words_easy.txt",
            Difficulty.MEDIUM: "words_medium.txt",
            Difficulty.HARD: "words_hard.txt"
        }

        for difficulty, filename in difficulty_files.items():
            filepath = os.path.join(self.data_dir, filename)
            try:
                with open(filepath, 'r') as f:
                    words = [line.strip().lower() for line in f if line.strip()]
                    self.word_lists[difficulty] = words
                print(f"Loaded {len(words)} words for {difficulty.value} difficulty")
            except FileNotFoundError:
                print(f"Warning: Could not find {filepath}")
            except Exception as e:
                print(f"Error loading {filepath}: {e}")

    def get_random_word(self, difficulty: Difficulty) -> Optional[str]:
        """
        Get a random word from the specified difficulty level

        Args:
            difficulty: The difficulty level

        Returns:
            A random word or None if no words available
        """
        words = self.word_lists.get(difficulty, [])
        if not words:
            return None
        return random.choice(words)

    def get_word_count(self, difficulty: Difficulty) -> int:
        """Get the number of words for a difficulty level"""
        return len(self.word_lists.get(difficulty, []))

    def get_attempts_for_difficulty(self, difficulty: Difficulty) -> int:
        """Get the number of allowed attempts for a difficulty level"""
        attempts_map = {
            Difficulty.EASY: 8,
            Difficulty.MEDIUM: 10,
            Difficulty.HARD: 12
        }
        return attempts_map.get(difficulty, 6)

    def get_hints_for_word(self, word: str, difficulty: Difficulty) -> List[str]:
        """
        Generate hints for a word based on difficulty

        Args:
            word: The target word
            difficulty: The difficulty level

        Returns:
            List of hints
        """
        hints = []

        # First hint: word length
        hints.append(f"The word has {len(word)} letters")

        # Second hint: first letter
        if difficulty in [Difficulty.EASY, Difficulty.MEDIUM]:
            hints.append(f"The word starts with '{word[0].upper()}'")

        # Third hint: last letter
        if difficulty == Difficulty.EASY:
            hints.append(f"The word ends with '{word[-1].upper()}'")

        # Fourth hint: vowels count
        vowels = sum(1 for char in word if char in 'aeiou')
        hints.append(f"The word contains {vowels} vowel(s)")

        # Fifth hint: category or pattern
        if len(word) > 5:
            middle = len(word) // 2
            hints.append(f"The middle letter is '{word[middle].upper()}'")

        return hints

    def validate_word_exists(self, word: str, difficulty: Difficulty) -> bool:
        """
        Check if a word exists in the word list

        Args:
            word: The word to check
            difficulty: The difficulty level

        Returns:
            True if word exists, False otherwise
        """
        return word.lower() in self.word_lists.get(difficulty, [])
