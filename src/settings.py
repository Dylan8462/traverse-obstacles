# settings.py

from pathlib import Path

FPS: int = 60


MASTER_VOLUME: float = 0.75


TILE: int = 16

COLS: int = 13
ROWS: int = 15

WIDTH: int = COLS * TILE
HEIGHT: int = ROWS * TILE

SCALE: int = 3


WHITE: tuple[int, int, int] = (255, 255, 255)


ROOT_DIR: Path = Path(__file__).resolve().parent.parent

AUDIO_DIR: Path = ROOT_DIR / "audio"

ASSETS_DIR: Path = ROOT_DIR / "assets"
SPRITESHEET: Path = ASSETS_DIR / "sprites.png"

DATA_DIR: Path = ROOT_DIR / "data"
SCORE_FILE: Path = DATA_DIR / "score.txt"