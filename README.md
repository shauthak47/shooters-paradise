# Shooter's Paradise

Shooter's Paradise is a single-player arcade game built with Python and Pygame for CPSC 250L. Move your spaceship across the bottom of the screen and hit the enemy before it reaches the bottom. Each hit earns one point, respawns the enemy, and increases its speed. You can have one shot on screen at a time. Each round starts with one life.

## Run the game

From the repository root, install Pygame and launch the game. The project was verified with Python 3.13 and Pygame 2.6.1.

```sh
python -m pip install -r requirements.txt
python src/final_game.py
```

| Control | Action |
| --- | --- |
| Left / Right arrows | Move the spaceship |
| Space | Fire |
| R | Start a new round from the game-over screen |
| Q | Quit from the game-over screen |
| Close window | Quit at any time |

## Project structure

| Path | What it contains |
| --- | --- |
| `src/final_game.py` | Launches the finished game. |
| `src/shooters_paradise/game.py` | Owns the game loop, input, round state, scoring, and screen layout. |
| `src/shooters_paradise/entities.py` | Defines the `Player`, `Enemy`, and `Projectile` objects. Each owns its screen position, movement, and drawing. |
| `src/shooters_paradise/assets.py` | Loads sprites, backgrounds, and sounds once per launch using repository-relative paths. |
| `SFX/` | Bundled artwork and audio. |
| `src/demo_game.py` | Starter example provided for the lab. |
| `LAB_ASSIGNMENT.md` | Original assignment and rubric. |

The `Game` object coordinates interactions between the entities. It checks whether the projectile and enemy rectangles overlap, updates the score and difficulty after a hit, and creates fresh entities when a round restarts.

## Suggested resume entry

**Shooter's Paradise | Python, Pygame | CPSC 250L**

- Co-developed a 2D arcade shooter featuring keyboard controls, projectile collisions, score tracking, and increasing enemy speed.
- Refactored the game into player, enemy, and projectile classes, with a central game loop that manages input, round state, and restarts.

## Credits

- Original game collaboration with Colin Skwirut.
- The original implementation referenced the [Pygame tutorial series](https://www.youtube.com/watch?v=8GF6O6vNXCc&list=PLhTjy8cBISEo3SzET7Fc3-b4miKWp41yX).
- Bundled sound effects are from Freesound. The shot is by community (81135), and the explosion is by crunchpixstudio (408449).
