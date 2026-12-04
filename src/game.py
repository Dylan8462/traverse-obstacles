# game.py

import pygame as pg

import settings as st
from audio import Audio
from gui import GUI
from level import Level
from player import Player
from states import GameState


class Game:
    def __init__(self) -> None:
        pg.init()

        pg.display.set_caption("Traverse Obstacles")

        Audio()
        self.gui = GUI()

        self.screen: pg.Surface = pg.display.set_mode((st.WIDTH * st.SCALE, st.HEIGHT * st.SCALE))
        self.canvas: pg.Surface = pg.Surface((st.WIDTH, st.HEIGHT))

        self.clock: pg.time.Clock = pg.time.Clock()

        self.dt: float = 0.0
        self.state: GameState = GameState.START

        self.level: Level = Level()
        self.player: Player = Player()

        self.font: pg.font.Font = pg.font.Font(None, 36)
        self.score_text: pg.Surface = self.font.render("Score: 0", True, st.WHITE)

        self.score: int = 0
        self.max: int = self.read_score()

    # main game loop
    def run(self) -> None:
        while self.state != GameState.QUIT:
            self.events()
            self.update()
            self.render()

            self.dt = self.clock.tick(st.FPS) / 1000

        pg.quit()

    # all events, game, key, etc
    def events(self) -> None:
        for event in pg.event.get():               # all events
            if event.type == pg.QUIT:                  # leaving game
                self.state = GameState.QUIT
                self.write_score()
                
            elif event.type == pg.KEYDOWN:             # key events
                if event.key == pg.K_ESCAPE:               # also leaving game
                    self.state = GameState.QUIT
                    self.write_score()

                elif event.key == pg.K_SPACE:              # space events
                    if self.state == GameState.START:          # starting game
                        self.state = GameState.PLAYING
                        Audio.play()

                    elif self.state == GameState.GAMEOVER:     # restarting game
                        self.state = GameState.PLAYING

                elif event.key == pg.K_p:                  # pausing
                    if self.state == GameState.PLAYING:
                        self.state = GameState.PAUSED
                        Audio.pause()

                    elif self.state == GameState.PAUSED:
                        self.state = GameState.PLAYING
                        Audio.unpause()

                elif self.state == GameState.PLAYING:      # player movement
                    self.player.keyvent(event.key)

    # all updates
    def update(self) -> None:
        if self.state != GameState.PLAYING:
            return

        # updates
        self.level.update(self.dt)
        self.player.update()

        # collisions
        for car in self.level.cars:
            if car.hitbox().colliderect(self.player.hitbox()):
                self.player.die()

                self.max = max(self.max, self.score)
                self.score = 0
                self.score_text = self.font.render(f"Score: {self.score}", True, st.WHITE)

                self.state = GameState.GAMEOVER

        # made it across
        if self.player.row == 0:
            Audio.sfx("complete")

            self.score += 1
            self.score_text = self.font.render(f"Score: {self.score}", True, st.WHITE)
            
            self.level.populate()
            self.player.reset()

    # render all items
    def render(self) -> None:
        self.level.draw(self.canvas)
        self.player.draw(self.canvas)

        pg.transform.scale(self.canvas, self.screen.get_size(), self.screen)

        self.screen.blit(self.score_text, (10, 10))

        match self.state:
            case GameState.START:    self.gui.draw(self.screen, GameState.START, self.score, self.max)
            case GameState.PAUSED:   self.gui.draw(self.screen, GameState.PAUSED, self.score, self.max)
            case GameState.GAMEOVER: self.gui.draw(self.screen, GameState.GAMEOVER, self.score, self.max)

        pg.display.flip()

    def write_score(self) -> None:
        st.DATA_DIR.mkdir(exist_ok = True)
        st.SCORE_FILE.write_text(str(self.max))

    def read_score(self) -> int:
        return int(st.SCORE_FILE.read_text()) if st.SCORE_FILE.exists() else 0
