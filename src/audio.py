# audio.py

import pygame as pg

import settings as st

sounds: dict[str, pg.mixer.Sound] = {}
channels: dict[str, tuple[int, pg.mixer.Sound]] = {}

class Audio:
    def __init__(self) -> None:
        sounds["hop"] = pg.mixer.Sound(f"{st.AUDIO_DIR}/hop.wav")
        sounds["jump"] = pg.mixer.Sound(f"{st.AUDIO_DIR}/jump.wav")
        sounds["die"] = pg.mixer.Sound(f"{st.AUDIO_DIR}/die.wav")
        sounds["complete"] = pg.mixer.Sound(f"{st.AUDIO_DIR}/level_complete.wav")

        pg.mixer.music.load(f"{st.AUDIO_DIR}/background.mp3")
        pg.mixer.music.set_volume(0.75)

        sounds["jump"].set_volume(0.1)

        for channel, (name, sound) in enumerate(sounds.items()):
            channels[name] = (channel, sound)

    @classmethod
    def sfx(cls, name: str) -> None:
        channel, sound = channels[name]
        pg.mixer.Channel(channel).play(sound)

    @classmethod
    def play(cls) -> None:
        pg.mixer.music.play(-1)
