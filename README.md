# Terminal Word Quest 🎮

A command-line puzzle game inspired by word challenges like Wordle. Test your word-guessing skills with multiple difficulty levels, hints, scoring systems, and a persistent leaderboard!

## Features ✨

- **Multiple Difficulty Levels**: Easy, Medium, and Hard modes with varying word lengths and attempt limits
- **Smart Hint System**: Get contextual hints to help you guess (with score penalties)
- **Color-Coded Feedback**: Visual feedback showing correct letters, misplaced letters, and incorrect letters
- **Scoring System**: Dynamic scoring based on attempts, time, and hints used
- **Timer**: Race against the clock for bonus points
- **Leaderboard**: SQLite-powered persistent leaderboard to track top scores
- **Player Statistics**: View your game history and performance stats
- **Word Lists**: Curated word lists stored in local files for each difficulty level

## Screenshots 📸

```
╔═══════════════════════════════════════════════╗
║     TERMINAL WORD QUEST - PUZZLE GAME         ║
║          Guess the Hidden Word!               ║
╚═══════════════════════════════════════════════╝

Player: Alice
Difficulty: MEDIUM
Attempts: 3/10
Time: 01:23
Word Length: 7 letters

Your guesses:

1.  P  Y  T  H  O  N
   🟢 🟢 ⚪ 🟡 🟢 ⚪ ⚪
```

## Installation 🚀

### Prerequisites

- Python 3.7 or higher
- No external dependencies required (uses only Python standard library)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/terminal-word-quest.git
cd terminal-word-quest
```

2. Make the main script executable (optional):
```bash
chmod +x main.py
```

3. Run the game:
```bash
python main.py
```

Or if you made it executable:
```bash
./main.py
```

## Project Structure 📁

```
terminal-word-quest/
├── word_quest/           # Main game package
│   ├── __init__.py      # Package initialization
│   ├── game.py          # Core game logic and menu system
│   ├── words.py         # Word management and difficulty levels
│   ├── leaderboard.py   # SQLite-powered leaderboard
│   ├── scoring.py       # Scoring system and timer
│   └── utils.py         # Utility functions and display helpers
├── data/                # Word lists
│   ├── words_easy.txt   # Easy difficulty words (3-5 letters)
│   ├── words_medium.txt # Medium difficulty words (6-8 letters)
│   └── words_hard.txt   # Hard difficulty words (9+ letters)
├── main.py             # Entry point
├── requirements.txt    # Python dependencies (none required!)
├── .gitignore         # Git ignore rules
└── README.md          # This file
```

## How to Play 🎯

### Objective
Guess the hidden word within the allowed number of attempts.

### Gameplay

1. **Select Difficulty**: Choose Easy, Medium, or Hard
2. **Enter Your Name**: Track your scores on the leaderboard
3. **Start Guessing**: Type your guess and press Enter
4. **Read the Feedback**:
   - 🟢 **Green**: Letter is correct and in the right position
   - 🟡 **Yellow**: Letter is in the word but wrong position
   - ⚪ **Gray**: Letter is not in the word
5. **Use Hints**: Type `hint` to get a clue (costs points)
6. **Win**: Guess the word before running out of attempts!

### Difficulty Levels

| Difficulty | Word Length | Attempts | Hints |
|------------|-------------|----------|--------|
| Easy       | 3-5 letters | 8        | 3      |
| Medium     | 6-8 letters | 10       | 3      |
| Hard       | 9+ letters  | 12       | 3      |

### Scoring System

Your score is calculated based on:
- **Base Score**: Varies by difficulty (100/200/300)
- **Attempts Bonus**: 25 points per remaining attempt
- **Time Bonus**: Up to 150 points for quick solutions
- **Hint Penalty**: -20 points per hint used

### Tips for Success 💡

- Start with common vowels (A, E, I, O, U)
- Pay close attention to letter positions
- Use the elimination strategy
- Save hints for when you're really stuck
- The faster you solve, the higher your score!

## Game Modes 🎲

### 1. Play Game
Start a new game with your chosen difficulty level.

### 2. View Leaderboard
See top scores across all difficulties or filter by specific difficulty.

### 3. View My Stats
Check your personal statistics including:
- Total games played
- Best score
- Average score
- Games by difficulty

### 4. How to Play
In-game help and instructions.

## Technical Details 🔧

### Technologies Used
- **Python 3.7+**: Core programming language
- **SQLite**: Persistent data storage for leaderboard
- **Standard Library Only**: No external dependencies!

### Key Concepts Demonstrated
- Object-Oriented Programming (OOP)
- File I/O operations
- Database operations with SQLite
- Game loops and state management
- Input validation
- Timer implementation
- Scoring algorithms
- ANSI color codes for terminal output

### Database Schema

```sql
CREATE TABLE scores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    player_name TEXT NOT NULL,
    difficulty TEXT NOT NULL,
    score INTEGER NOT NULL,
    time_taken REAL NOT NULL,
    attempts_used INTEGER NOT NULL,
    word_length INTEGER NOT NULL,
    date_played TEXT NOT NULL
);
```

## Customization 🛠️

### Adding Your Own Words

Edit the word list files in the `data/` directory:
- `words_easy.txt` - Add short words (3-5 letters)
- `words_medium.txt` - Add medium words (6-8 letters)
- `words_hard.txt` - Add long words (9+ letters)

Each word should be on its own line. The game will automatically load them on startup.

### Modifying Scoring

Edit `word_quest/scoring.py` to customize:
- Base scores per difficulty
- Time thresholds and bonuses
- Attempt bonus multipliers
- Hint penalties

### Changing Difficulty Settings

Modify `word_quest/words.py` to adjust:
- Number of attempts per difficulty
- Hint generation rules
- Word validation rules

## Development 👨‍💻

### Running Tests

Currently, the project uses manual testing. To test:

1. Run the game: `python main.py`
2. Test each menu option
3. Play games at each difficulty level
4. Verify scoring calculations
5. Check leaderboard persistence

### Future Enhancements

Potential features for future versions:
- [ ] Multiplayer mode
- [ ] Daily challenge word
- [ ] Word categories (animals, cities, etc.)
- [ ] Custom word lists
- [ ] Achievements system
- [ ] Sound effects (optional)
- [ ] Web-based version
- [ ] API for word validation
- [ ] Export statistics to CSV
- [ ] Color themes

## Contributing 🤝

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Contribution Ideas
- Add more word lists
- Improve hint algorithms
- Add new game modes
- Enhance UI/UX
- Write unit tests
- Improve documentation

## Troubleshooting 🔍

### Common Issues

**Q: The game won't start**
- A: Ensure Python 3.7+ is installed: `python --version`
- A: Check that the `data/` directory exists with word files

**Q: Colors don't display correctly**
- A: Your terminal may not support ANSI colors
- A: Try a different terminal emulator (e.g., iTerm2, Windows Terminal)

**Q: Leaderboard isn't saving**
- A: Check file permissions in the project directory
- A: Ensure SQLite is available (included in Python standard library)

**Q: Word lists are empty**
- A: Verify the `data/` directory exists
- A: Check that word files are not empty
- A: Ensure proper file encoding (UTF-8)

## License 📄

This project is licensed under the MIT License - see below for details:

```
MIT License

Copyright (c) 2024 Terminal Word Quest

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Acknowledgments 🙏

- Inspired by Wordle and classic word puzzle games
- Built as an educational project to demonstrate Python game development
- Thanks to the open-source community for inspiration and support

## Contact 📧

Questions or suggestions? Feel free to:
- Open an issue on GitHub
- Submit a pull request
- Contact the maintainers

---

**Happy Word Questing! 🎮📚**

*Made with ❤️ and Python*
