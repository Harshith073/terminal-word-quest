"""
Leaderboard system with SQLite persistence
"""

import sqlite3
import os
from datetime import datetime
from typing import List, Dict, Optional
from word_quest.words import Difficulty


class Leaderboard:
    """Manages the game leaderboard with SQLite database"""

    def __init__(self, db_path: str = "leaderboard.db"):
        """
        Initialize the leaderboard

        Args:
            db_path: Path to the SQLite database file
        """
        self.db_path = db_path
        self.init_database()

    def init_database(self):
        """Create the database and tables if they don't exist"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Create scores table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS scores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_name TEXT NOT NULL,
                difficulty TEXT NOT NULL,
                score INTEGER NOT NULL,
                time_taken REAL NOT NULL,
                attempts_used INTEGER NOT NULL,
                word_length INTEGER NOT NULL,
                date_played TEXT NOT NULL
            )
        ''')

        # Create index for faster queries
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_difficulty_score
            ON scores(difficulty, score DESC)
        ''')

        conn.commit()
        conn.close()

    def add_score(
        self,
        player_name: str,
        difficulty: Difficulty,
        score: int,
        time_taken: float,
        attempts_used: int,
        word_length: int
    ):
        """
        Add a new score to the leaderboard

        Args:
            player_name: Name of the player
            difficulty: Game difficulty
            score: Total score achieved
            time_taken: Time taken in seconds
            attempts_used: Number of attempts used
            word_length: Length of the word guessed
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        date_played = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute('''
            INSERT INTO scores
            (player_name, difficulty, score, time_taken, attempts_used, word_length, date_played)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            player_name,
            difficulty.value,
            score,
            time_taken,
            attempts_used,
            word_length,
            date_played
        ))

        conn.commit()
        conn.close()

    def get_top_scores(
        self,
        difficulty: Optional[Difficulty] = None,
        limit: int = 10
    ) -> List[Dict]:
        """
        Get top scores from the leaderboard

        Args:
            difficulty: Filter by difficulty (None for all)
            limit: Maximum number of scores to return

        Returns:
            List of score dictionaries
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        if difficulty:
            query = '''
                SELECT player_name, difficulty, score, time_taken,
                       attempts_used, word_length, date_played
                FROM scores
                WHERE difficulty = ?
                ORDER BY score DESC, time_taken ASC
                LIMIT ?
            '''
            cursor.execute(query, (difficulty.value, limit))
        else:
            query = '''
                SELECT player_name, difficulty, score, time_taken,
                       attempts_used, word_length, date_played
                FROM scores
                ORDER BY score DESC, time_taken ASC
                LIMIT ?
            '''
            cursor.execute(query, (limit,))

        rows = cursor.fetchall()
        conn.close()

        scores = []
        for row in rows:
            scores.append({
                "player_name": row[0],
                "difficulty": row[1],
                "score": row[2],
                "time_taken": row[3],
                "attempts_used": row[4],
                "word_length": row[5],
                "date_played": row[6]
            })

        return scores

    def get_player_stats(self, player_name: str) -> Dict:
        """
        Get statistics for a specific player

        Args:
            player_name: Name of the player

        Returns:
            Dictionary with player statistics
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Total games played
        cursor.execute(
            'SELECT COUNT(*) FROM scores WHERE player_name = ?',
            (player_name,)
        )
        total_games = cursor.fetchone()[0]

        # Best score
        cursor.execute(
            'SELECT MAX(score) FROM scores WHERE player_name = ?',
            (player_name,)
        )
        best_score = cursor.fetchone()[0] or 0

        # Average score
        cursor.execute(
            'SELECT AVG(score) FROM scores WHERE player_name = ?',
            (player_name,)
        )
        avg_score = cursor.fetchone()[0] or 0

        # Games by difficulty
        cursor.execute('''
            SELECT difficulty, COUNT(*)
            FROM scores
            WHERE player_name = ?
            GROUP BY difficulty
        ''', (player_name,))

        difficulty_stats = {row[0]: row[1] for row in cursor.fetchall()}

        conn.close()

        return {
            "player_name": player_name,
            "total_games": total_games,
            "best_score": best_score,
            "average_score": round(avg_score, 2),
            "difficulty_stats": difficulty_stats
        }

    def display_leaderboard(
        self,
        difficulty: Optional[Difficulty] = None,
        limit: int = 10
    ):
        """
        Display the leaderboard

        Args:
            difficulty: Filter by difficulty
            limit: Number of entries to show
        """
        scores = self.get_top_scores(difficulty, limit)

        if not scores:
            print("\nNo scores yet! Be the first to play!\n")
            return

        # Header
        difficulty_str = f" - {difficulty.value.upper()}" if difficulty else " - ALL DIFFICULTIES"
        print("\n" + "="*80)
        print(f"TOP {limit} SCORES{difficulty_str}")
        print("="*80)
        print(f"{'Rank':<6}{'Player':<20}{'Difficulty':<12}{'Score':<10}{'Time':<10}{'Attempts':<10}")
        print("-"*80)

        # Scores
        for i, score in enumerate(scores, 1):
            time_str = f"{int(score['time_taken'])}s"
            print(
                f"{i:<6}"
                f"{score['player_name']:<20}"
                f"{score['difficulty']:<12}"
                f"{score['score']:<10}"
                f"{time_str:<10}"
                f"{score['attempts_used']:<10}"
            )

        print("="*80 + "\n")

    def display_player_stats(self, player_name: str):
        """Display statistics for a player"""
        stats = self.get_player_stats(player_name)

        if stats['total_games'] == 0:
            print(f"\nNo games found for player '{player_name}'\n")
            return

        print("\n" + "="*50)
        print(f"STATISTICS FOR {player_name.upper()}")
        print("="*50)
        print(f"Total Games Played:    {stats['total_games']}")
        print(f"Best Score:            {stats['best_score']}")
        print(f"Average Score:         {stats['average_score']}")
        print("\nGames by Difficulty:")

        for difficulty, count in stats['difficulty_stats'].items():
            print(f"  {difficulty.capitalize():<10} {count} game(s)")

        print("="*50 + "\n")

    def clear_all_scores(self):
        """Clear all scores from the database (use with caution!)"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM scores')
        conn.commit()
        conn.close()
        print("All scores have been cleared!")
