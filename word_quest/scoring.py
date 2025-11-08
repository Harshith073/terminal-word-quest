"""
Scoring system for the word puzzle game
"""

import time
from typing import Dict
from word_quest.words import Difficulty


class ScoreCalculator:
    """Calculates scores based on game performance"""

    # Base scores for different difficulty levels
    BASE_SCORES = {
        Difficulty.EASY: 100,
        Difficulty.MEDIUM: 200,
        Difficulty.HARD: 300
    }

    # Time thresholds for time bonuses (in seconds)
    TIME_THRESHOLDS = {
        Difficulty.EASY: [30, 60, 120],      # < 30s, < 60s, < 120s
        Difficulty.MEDIUM: [60, 120, 180],   # < 60s, < 120s, < 180s
        Difficulty.HARD: [90, 180, 300]      # < 90s, < 180s, < 300s
    }

    # Time bonus points
    TIME_BONUSES = [150, 100, 50]  # Points for each threshold

    # Points per remaining attempt
    ATTEMPT_BONUS = 25

    @staticmethod
    def calculate_score(
        difficulty: Difficulty,
        attempts_used: int,
        max_attempts: int,
        time_taken: float,
        hints_used: int = 0
    ) -> Dict[str, int]:
        """
        Calculate the final score

        Args:
            difficulty: Game difficulty level
            attempts_used: Number of attempts used
            max_attempts: Maximum attempts allowed
            time_taken: Time taken in seconds
            hints_used: Number of hints used

        Returns:
            Dictionary with score breakdown
        """
        # Base score
        base_score = ScoreCalculator.BASE_SCORES.get(difficulty, 100)

        # Attempts bonus
        remaining_attempts = max_attempts - attempts_used
        attempts_bonus = remaining_attempts * ScoreCalculator.ATTEMPT_BONUS

        # Time bonus
        time_bonus = 0
        thresholds = ScoreCalculator.TIME_THRESHOLDS.get(
            difficulty,
            [60, 120, 180]
        )

        for threshold, bonus in zip(thresholds, ScoreCalculator.TIME_BONUSES):
            if time_taken < threshold:
                time_bonus = bonus
                break

        # Hint penalty
        hint_penalty = hints_used * 20

        # Calculate total
        total_score = max(0, base_score + attempts_bonus + time_bonus - hint_penalty)

        return {
            "base_score": base_score,
            "attempts_bonus": attempts_bonus,
            "time_bonus": time_bonus,
            "hint_penalty": hint_penalty,
            "total_score": total_score
        }

    @staticmethod
    def format_score_breakdown(score_data: Dict[str, int]) -> str:
        """Format score breakdown for display"""
        lines = [
            "\n" + "="*50,
            "SCORE BREAKDOWN",
            "="*50,
            f"Base Score:           +{score_data['base_score']:>5}",
            f"Attempts Bonus:       +{score_data['attempts_bonus']:>5}",
            f"Time Bonus:           +{score_data['time_bonus']:>5}",
        ]

        if score_data['hint_penalty'] > 0:
            lines.append(f"Hint Penalty:         -{score_data['hint_penalty']:>5}")

        lines.extend([
            "-"*50,
            f"TOTAL SCORE:          {score_data['total_score']:>6}",
            "="*50 + "\n"
        ])

        return "\n".join(lines)


class GameTimer:
    """Timer for tracking game duration"""

    def __init__(self):
        """Initialize the timer"""
        self.start_time = None
        self.end_time = None
        self.pause_start = None
        self.total_pause_time = 0

    def start(self):
        """Start the timer"""
        self.start_time = time.time()
        self.total_pause_time = 0

    def pause(self):
        """Pause the timer"""
        if self.start_time and not self.pause_start:
            self.pause_start = time.time()

    def resume(self):
        """Resume the timer"""
        if self.pause_start:
            self.total_pause_time += time.time() - self.pause_start
            self.pause_start = None

    def stop(self):
        """Stop the timer"""
        if self.pause_start:
            self.resume()
        self.end_time = time.time()

    def get_elapsed_time(self) -> float:
        """
        Get elapsed time in seconds

        Returns:
            Elapsed time in seconds
        """
        if not self.start_time:
            return 0

        if self.end_time:
            total_time = self.end_time - self.start_time
        else:
            total_time = time.time() - self.start_time

        # Subtract pause time
        pause_time = self.total_pause_time
        if self.pause_start:
            pause_time += time.time() - self.pause_start

        return max(0, total_time - pause_time)

    def reset(self):
        """Reset the timer"""
        self.start_time = None
        self.end_time = None
        self.pause_start = None
        self.total_pause_time = 0
