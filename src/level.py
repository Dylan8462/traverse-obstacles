# level.py

import random

import pygame as pg

import settings as st
from enemy import Enemy
from object import Object


class Level:
    """
     Pre-rendered grass/road background
     plus the cars on it
    """

    def __init__(self) -> None:
        # background is drawn once here instead of tile by tile every frame
        self.background: pg.Surface = pg.Surface((st.WIDTH, st.HEIGHT))
        self.cars: list[Enemy] = []
        
        self.populate()

    # Put cars on every row
    def populate(self) -> None:
        self.cars.clear()

        self.layout = self.make_layout()
        self.make_background()

        for row, kind in enumerate(self.layout):
            if kind != 'R':
                continue
            
            direction = random.choice((-1, 1))
            speed = random.uniform(30, 70)
            
            for i in range(3):
                self.cars.append(Enemy(row, i * 80 + random.randint(0, 30), direction, speed))

    def make_layout(self) -> list[str]:
        plan: list[str] = ['G']
        kind = 'R'

        while len(plan) < st.ROWS - 1:
            if kind == 'R':
                n = random.randint(2, 4)                          # 2-4 roads in a row
            else:
                n = random.choices((1, 2), weights = (3, 1))[0]     # mostly single grass, sometimes double

            plan.extend(kind * n)

            kind = 'G' if kind == 'R' else 'R'

        plan = plan[:st.ROWS - 1]   # trim overshoot
        plan.append('G')

        return plan

    def make_background(self) -> None:
        grass = Object.sprite(0, 0)
        road = Object.sprite(32, 0)

        for row, kind in enumerate(self.layout):
            tile = road if kind == 'R' else grass
            
            for col in range(st.COLS):
                self.background.blit(tile, (col * st.TILE, row * st.TILE))

    def update(self, dt: float) -> None:
        for car in self.cars:
            car.update(dt)

    def draw(self, canvas: pg.Surface) -> None:
        canvas.blit(self.background, (0, 0))
        for car in self.cars:
            car.draw(canvas)
