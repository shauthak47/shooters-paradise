import pygame
import math
from pygame.locals import *
import random
import time


class DemoGame:

    def __init__(self, screen_size=(1280, 720)):
        self.screen_size = screen_size

        # Initialize PyGame
        pygame.init()
        self.screen = pygame.display.set_mode(screen_size)
        pygame.display.set_caption("My First Game")

        # Define a few colors
        self.white = (255, 255, 255)
        self.black = (0, 0, 0)
        self.cnu_blue = (0, 44, 118)

        self.new_game()

    def run(self):
        while True:
            self.loop()

