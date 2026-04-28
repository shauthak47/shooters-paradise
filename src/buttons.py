import pygame
import os

from src import final_game

start_button = pygame.image.load(os.path.join('SFX', 'start_button.png'))
quit_button = pygame.image.load(os.path.join('SFX', 'quit_button.png'))
class Buttons:
    screen = final_game.DemoGame.screen
    def __init__(self, x,y, image):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.top_left = (x,y)
    def draw(self):
        Buttons.screen.blit(self.image, (self.rect.x,self.rect.y))