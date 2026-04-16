import pygame
import math
from pygame.locals import *
import random
import time


class DemoGame:

    def __init__(self, screen_size=(1280, 720)):
        self.screen_size = screen_size

        self.image = pygame.surface.Surface([100,100])
        self.image.fill((255,255,255))

        pygame.draw.rect(self.image, (255,255,255), pygame.Rect(0, 0, 100, 100))

        self.rect = self.image.get_rect()
        # Initialize PyGame
        pygame.init()
        self.screen = pygame.display.set_mode(screen_size)
        pygame.display.set_caption("Shooter's Paradise")

        pygame.clock = pygame.time.Clock()


        # self.new_game()

    def loop(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
        pygame.draw.rect(self.image, (255, 255, 255), pygame.Rect(0, 0, 100, 100))
    def run(self):
        while True:
            self.loop()
if __name__ == '__main__':
    game = DemoGame((800, 600))
    game.run()