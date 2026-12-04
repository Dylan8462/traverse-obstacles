# audio.py

import pygame as pg

import settings as st

sounds: dict[str, pg.mixer.Sound] = {}
channels: dict[str, tuple[int, pg.mixer.Sound]] = {}

class Audio:
    def __init__(self) -> None:
        sounds["hop"] = pg.mixer.Sound(f"{st.AUDIO_DIR}/hop.wav")
        sounds["die"] = pg.mixer.Sound(f"{st.AUDIO_DIR}/die.wav")
        sounds["complete"] = pg.mixer.Sound(f"{st.AUDIO_DIR}/level_complete.wav")

        pg.mixer.music.load(f"{st.AUDIO_DIR}/background.mp3")
        pg.mixer.music.set_volume(0.55)

        sounds["hop"].set_volume(0.25)
        sounds["die"].set_volume(0.45)
        sounds["complete"].set_volume(0.5)

        pg.mixer.music.set_volume(pg.mixer.music.get_volume() * st.MASTER_VOLUME)
        for sound in sounds.values():
            sound.set_volume(sound.get_volume() * st.MASTER_VOLUME)

        for channel, (name, sound) in enumerate(sounds.items()):
            channels[name] = (channel, sound)

    @classmethod
    def sfx(cls, name: str) -> None:
        channel, sound = channels[name]
        pg.mixer.Channel(channel).play(sound)

    @classmethod
    def play(cls) -> None:
        pg.mixer.music.play(-1)

    @classmethod
    def pause(cls) -> None:
        pg.mixer.music.pause()

    @classmethod
    def unpause(cls) -> None:
        pg.mixer.music.unpause()
