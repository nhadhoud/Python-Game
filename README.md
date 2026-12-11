# Python Game

A Pygame obstacle game. The character moves diagonally across the screen; reverse direction to avoid obstacles and reach the right edge.

## Setup

Install Python 3, then run these commands from the repository root:

```sh
python -m pip install pygame mysql-connector-python
cd "CS NEA"
python "cs project iteration 5.py"
```

Keep the supplied `Settings.txt` and PNG files beside the script. The leaderboard uses a local MySQL server with settings in the script; the included `.db` file isn't used by the leaderboard. A database server isn't needed to open the menu or start a level.

## Controls

- Click **Play** and enter a name if prompted.
- **Space** reverses vertical direction. **Esc** opens the pause menu.
- Reach the right edge to advance. Difficulty controls obstacle generation and speed.

## Troubleshooting

- **Missing module:** install the dependencies using the same Python interpreter that launches the game.
- **Missing image or settings file:** launch from `CS NEA` with the supplied files.
- **Leaderboard connection error:** check the local MySQL server and the connection settings in the script. Don't commit local credentials.
