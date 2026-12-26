# Python Game

A Pygame obstacle game. The character moves diagonally across the screen; reverse direction to avoid obstacles and reach the right edge.

## Setup

Install Python 3, then run these commands from the repository root:

```sh
python -m pip install pygame mysql-connector-python
cd "CS NEA"
python "cs project iteration 5.py"
```

Keep the PNG files beside the script. A fresh checkout starts at 800×600 on Normal difficulty. Click **Play** to enter your name, then click **Confirm**. The leaderboard is optional. Without database settings, you can play normally but scores won't be saved. The included `.db` file isn't used.

## Settings

The game keeps settings in memory and saves changes to `settings.json` outside the repository:

- Windows: `%LOCALAPPDATA%\Python-Game\settings.json`
- macOS: `~/Library/Application Support/Python-Game/settings.json`
- Linux: `$XDG_CONFIG_HOME/Python-Game/settings.json`, or `~/.config/Python-Game/settings.json` if unset.

On first launch, the game imports an existing `CS NEA/Settings.txt` without changing it. Keep that file beside the script until you have launched the updated game. After that, the JSON file is used. To reset to defaults, close the game and move both settings files aside before relaunching.

## Optional leaderboard setup

With MySQL or MariaDB running locally, run this SQL as a database administrator. Replace the example password before running it:

```sql
CREATE DATABASE IF NOT EXISTS mydatabase;
CREATE USER 'python_game'@'127.0.0.1' IDENTIFIED BY 'replace-with-a-local-password';
GRANT CREATE, SELECT, INSERT, UPDATE ON mydatabase.* TO 'python_game'@'127.0.0.1';
```

Set these in the same terminal you use to launch the game (PowerShell):

```powershell
$env:PYTHON_GAME_DB_USER = 'python_game'
$env:PYTHON_GAME_DB_PASSWORD = 'replace-with-a-local-password'
```

In Bash, use `export PYTHON_GAME_DB_USER=python_game` and `export PYTHON_GAME_DB_PASSWORD='replace-with-a-local-password'`.

The defaults are `127.0.0.1` and `mydatabase`. To point to a different host or existing database, set `PYTHON_GAME_DB_HOST` or `PYTHON_GAME_DB_NAME` before launching. Keep pointing at your existing database to retain saved scores. The game creates the `Player` table if needed and does not replace it. The setup was verified with MariaDB 11.8; Oracle MySQL was not tested.

## Controls

- Click **Play** and enter a name if prompted.
- **Space** reverses vertical direction. **Esc** opens the pause menu.
- Reach the right edge to advance. Difficulty controls obstacle generation and speed.

## Troubleshooting

- **Missing module:** install the dependencies using the same Python interpreter that launches the game.
- **Missing image or settings file:** launch from `CS NEA` with the supplied files.
- **Leaderboard unavailable:** if the database is configured but offline, the game still runs and scores cannot be saved. Check that the server is running and that the database and account match the environment variables. Don't commit local credentials.
