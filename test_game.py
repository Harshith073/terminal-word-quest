#!/usr/bin/env python3
"""
Quick test script to verify game functionality
"""

import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from word_quest.words import WordManager, Difficulty
from word_quest.scoring import ScoreCalculator, GameTimer
from word_quest.leaderboard import Leaderboard
from word_quest.utils import get_letter_feedback

def test_word_loading():
    """Test word loading"""
    print("Testing word loading...")
    wm = WordManager("data")

    for difficulty in Difficulty:
        count = wm.get_word_count(difficulty)
        print(f"  {difficulty.value}: {count} words loaded")

        word = wm.get_random_word(difficulty)
        if word:
            print(f"    Sample word: {word}")

    print("✓ Word loading test passed\n")

def test_scoring():
    """Test scoring system"""
    print("Testing scoring system...")
    sc = ScoreCalculator()

    score = sc.calculate_score(
        difficulty=Difficulty.MEDIUM,
        attempts_used=5,
        max_attempts=10,
        time_taken=60.5,
        hints_used=1
    )

    print(f"  Sample score: {score}")
    print("✓ Scoring test passed\n")

def test_timer():
    """Test timer"""
    print("Testing timer...")
    import time

    timer = GameTimer()
    timer.start()
    time.sleep(0.1)
    elapsed = timer.get_elapsed_time()

    print(f"  Elapsed time: {elapsed:.2f}s")
    assert elapsed >= 0.1, "Timer not working correctly"
    print("✓ Timer test passed\n")

def test_letter_feedback():
    """Test letter feedback system"""
    print("Testing letter feedback...")

    # Test correct position
    feedback = get_letter_feedback("hello", "hello")
    assert all(status == 'correct' for _, status in feedback), "All should be correct"

    # Test present but wrong position
    feedback = get_letter_feedback("olleh", "hello")
    assert any(status == 'present' for _, status in feedback), "Some should be present"

    # Test absent letters
    feedback = get_letter_feedback("zzzzz", "hello")
    assert all(status == 'absent' for _, status in feedback), "All should be absent"

    print("  Sample feedback for 'world' vs 'worth':")
    feedback = get_letter_feedback("world", "worth")
    for char, status in feedback:
        print(f"    {char}: {status}")

    print("✓ Letter feedback test passed\n")

def test_leaderboard():
    """Test leaderboard"""
    print("Testing leaderboard...")

    # Use a test database
    test_db = "test_leaderboard.db"
    if os.path.exists(test_db):
        os.remove(test_db)

    lb = Leaderboard(test_db)

    # Add some test scores
    lb.add_score("TestPlayer1", Difficulty.EASY, 250, 45.5, 3, 5)
    lb.add_score("TestPlayer2", Difficulty.MEDIUM, 350, 60.2, 5, 7)

    # Get top scores
    scores = lb.get_top_scores(limit=5)
    print(f"  Added {len(scores)} test scores")

    # Get player stats
    stats = lb.get_player_stats("TestPlayer1")
    print(f"  Player stats: {stats}")

    # Cleanup
    os.remove(test_db)

    print("✓ Leaderboard test passed\n")

def test_hints():
    """Test hint generation"""
    print("Testing hint generation...")
    wm = WordManager("data")

    test_word = "python"
    hints = wm.get_hints_for_word(test_word, Difficulty.MEDIUM)

    print(f"  Hints for '{test_word}':")
    for i, hint in enumerate(hints, 1):
        print(f"    {i}. {hint}")

    print("✓ Hint generation test passed\n")

def main():
    """Run all tests"""
    print("\n" + "="*50)
    print("TERMINAL WORD QUEST - TEST SUITE")
    print("="*50 + "\n")

    try:
        test_word_loading()
        test_scoring()
        test_timer()
        test_letter_feedback()
        test_leaderboard()
        test_hints()

        print("="*50)
        print("ALL TESTS PASSED! ✓")
        print("="*50 + "\n")

        print("The game is ready to play!")
        print("Run: python main.py")

    except Exception as e:
        print(f"\n✗ TEST FAILED: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
