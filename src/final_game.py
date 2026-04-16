import pygame
import math
from pygame.locals import *
import random
import time


class DemoGame:

    def __init__(self):
        self.width = 1200
        self.height = 800

        # Initialize PyGame
        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Shooter's Paradise")
        pygame.clock = pygame.time.Clock()

        self.player_width = 50
        self.player_height = 60
        self.player_x = self.width // 2 - self.player_width // 2
        self.player_y = self.height - self.player_height - 10
        self.player_speed = 1

        # self.new_game()

    def loop(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                bullets = []
                if event.key == pygame.K_SPACE:
                    bullet_x = self.player_x
                    bullet_y = self.player_y
                    bullets.append(pygame.Rect(bullet_x, bullet_y, 5, 7))
                

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.player_x > 0:
            self.player_x -= self.player_speed
        if keys[pygame.K_RIGHT] and self.player_x < self.width - self.player_width:
            self.player_x += self.player_speed

        self.screen.fill((0, 0, 0))
        pygame.draw.rect(self.screen, (255, 255, 255), (self.player_x, self.player_y, self.player_width, self.player_height))
        pygame.display.flip()
    def run(self):
        while True:
            self.loop()
if __name__ == '__main__':
    game = DemoGame()
    game.run()