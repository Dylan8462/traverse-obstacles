# Traverse Obstacles

Traverse Obstacles is a Crossy Road-style game written in Python with pygame. You play a chicken who hops across rows of busy roads to reach the far side without getting hit by a car.

## How to Run

**Requirements**

- Python 3.10 or newer
- pygame: `pip install pygame`

**To run** (from the project folder)

```
# Windows
py src\main.py

# Linux / macOS
python3 src/main.py
```

The game finds its sprites, audio, and save file relative to its own location, so it can be launched from any working directory. Keep original folder structure the same.

## Controls and Gameplay

**Controls**

| Key | Action |
| --- | --- |
| Arrows or WASD | Hop one tile in given direction |
| Space | Start game / restart |
| P | Pause / resume |
| Esc or close window | Quit |

**Gameplay**

- You start on the grass at the bottom of the screen.
- Get to the top row to cross the field. Each successful crossing is worth 1 point.
- Touching a car ends the game. Your score resets to 0 and your best score is kept.
- After every crossing, a new random arrangement of roads and grass is generated and the chicken returns to the start.
- You cannot hop off the edges of the screen.

<table align="center">
  <tr>
    <td align="center"><img src="screenshots/start.png" width="300" alt="Title screen"><br></td>
    <td align="center"><img src="screenshots/playing.png" width="300" alt="Gameplay"><br></td>
    <td align="center"><img src="screenshots/gameover.png" width="300" alt="Game Over"><br></td>
    <td align="center"><img src="screenshots/paused.png" width="300" alt="Paused"><br></td>
  </tr>
</table>


## Features Completed

- Grid-based movement with arrow keys and WASD; the sprite turns to face the direction of the hop
- Cars on every road row, each with its own random direction and speed; cars wrap around to the other side when they leave the screen
- Best score saved to disk (`data/score.txt`) and loaded on the next launch
- Randomly generated levels: 2-4 road rows in a row, separated by 1-2 strips of grass, with safe grass at the top and bottom; a new layout every crossing
- Sound effects for hopping, dying, and completing a crossing, and looping background music
- Pre-rendered background and cars assigned per row

## Known Bugs

- The hop sound plays even when the chicken is against the edge of the screen and does not actually move.
- Difficulty does not increase; car speeds stay in the same range no matter how high your score is.

## Credits

- Sound effects from [Pixabay](https://pixabay.com/sound-effects/)
- Level music from [KHInsider](https://downloads.khinsider.com/game-soundtracks/album/crossy-road-castle-ios) by [Hipster Whale](https://www.hipsterwhale.com/)
- Sprite sheet from [Claude](https://claude.ai)
- Font is pygame built-in default