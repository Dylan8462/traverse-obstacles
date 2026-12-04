# gui.py

import settings as st
import pygame as pg

from states import GameState

class GUI:
    def __init__(self):
        self.title_font = pg.font.Font(None, 72)
        self.words_font = pg.font.Font(None, 36)

        self.title: str = ""
        self.words: list[str] = []
        
        self.surf: pg.Surface
        self.rect: pg.Rect


    def draw(self, screen: pg.Surface, state: GameState, score: int, max: int) -> None:
        dim: pg.Surface = pg.Surface(screen.get_size(), pg.SRCALPHA)
        dim.fill((0, 0, 0, 140))

        screen.blit(dim, (0, 0))

        x: int = screen.get_width() // 2
        y: int = screen.get_height() // 2 - 50

        # get title and words based on state
        match state:
            case GameState.START:    self.title, self.words = "Traverse Obstacles", ["Arrow keys / WASD to move", "Space to start"]
            case GameState.PAUSED:   self.title, self.words = "Paused", ["P to resume"]
            case GameState.GAMEOVER: self.title, self.words = "Game Over", [f"Score: {score}    Best: {max}", "Space to restart"]

        # print title
        self.surf = self.title_font.render(self.title, True, st.WHITE)
        self.rect = self.surf.get_rect(center = (x, y))

        y += 50

        screen.blit(self.surf, self.rect)

        # print words
        for line in self.words:
            self.surf = self.words_font.render(line, True, st.WHITE)
            self.rect = self.surf.get_rect(center = (x, y))
            
            y += 30

            screen.blit(self.surf, self.rect)