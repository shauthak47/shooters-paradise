"""Load the game's bundled artwork and sound effects once per launch."""

from pathlib import Path

import pygame


ASSET_DIRECTORY = Path(__file__).resolve().parents[2] / "SFX"


class Assets:
    def __init__(self):
        self.background = pygame.image.load(
            ASSET_DIRECTORY / "shooters_paradise_bg.jpg"
        ).convert()
        self.spaceship = pygame.image.load(
            ASSET_DIRECTORY / "spaceship.png"
        ).convert_alpha()
        self.shot = self._load_sound("freesound_community-shoot-1-81135.mp3")
        self.hit = self._load_sound("freesound_crunchpixstudio-explosion-408449.mp3")

    @staticmethod
    def _load_sound(filename: str) -> pygame.mixer.Sound | None:
        if pygame.mixer.get_init() is None:
            return None
        return pygame.mixer.Sound(ASSET_DIRECTORY / filename)
