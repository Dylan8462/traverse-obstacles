# gui.py

import pygame as pg

import settings as st
from states import GameState


class GUI:
    def __init__(self):
        self.title_font = pg.font.Font(None, 72)
        self.words_font = pg.font.Font(None, 36)

    def draw(self, screen: pg.Surface, state: GameState, score: int, max: int) -> None:
        dim: pg.Surface = pg.Surface(screen.get_size(), pg.SRCALPHA)
        dim.fill((0, 0, 0, 140))

        screen.blit(dim, (0, 0))

        title: str
        words: list[str]
                
        surf: pg.Surface
        rect: pg.Rect

        x: int = screen.get_width() // 2
        y: int = screen.get_height() // 2 - 50

        # get title and words based on state
        match state:
            case GameState.START:    title, words = "Traverse Obstacles", ["Arrow keys / WASD to move", "Space to start", f"Best: {max}"]
            case GameState.PAUSED:   title, words = "Paused", ["P to resume"]
            case GameState.GAMEOVER: title, words = "Game Over", [f"Score: {score}    Best: {max}", "Space to restart"]

        # print title
        surf = self.title_font.render(title, True, st.WHITE)
        rect = surf.get_rect(center = (x, y))

        y += 50

        screen.blit(surf, rect)

        # print words
        for line in words:
            surf = self.words_font.render(line, True, st.WHITE)
            rect = surf.get_rect(center = (x, y))
            
            y += 30

            screen.blit(surf, rect)
