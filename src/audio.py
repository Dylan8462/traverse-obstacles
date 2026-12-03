# audio.py

import pygame as pg

import settings as st

sounds: dict[str, pg.mixer.Sound] = {}

class Audio:
    def __init__(self) -> None:
        sounds["hop"] = pg.mixer.Sound(f"{st.AUDIO_DIR}/hop2n.wav")

    @classmethod
    def play(cls, name: str) -> None:
        sounds[name].play()
