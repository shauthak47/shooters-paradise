import pygame
import os

from src import final_game
start_button = pygame.image.load(os.path.join('SFX', 'start_button.png'))
quit_button = pygame.image.load(os.path.join('SFX', 'quit_button.png'))
class Buttons(final_game):
    def __init__(self, x,y, image):
        self.screen = super().__init__(self.screen)
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.top_left = (x,y)