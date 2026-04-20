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

        self.bullet_y = self.player_y
        self.bullet_speed = 1
        self.bullet_state = 'reloaded'

    def loop(self):
        self.screen.fill((0, 0, 0))
        pygame.draw.rect(self.screen, (255, 255, 255),
                         (self.player_x, self.player_y, self.player_width, self.player_height))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                # STILL WORKING HERE ----------------------------------------------------
                self.bullet_x = self.player_x
                if event.key == pygame.K_SPACE:
                    self.bullet_state = 'shoot'
        # Moves our character left and right using arrow keys
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.player_x > 0:
            self.player_x -= self.player_speed
        if keys[pygame.K_RIGHT] and self.player_x < self.width - self.player_width:
            self.player_x += self.player_speed
        # shoots bullet
        if self.bullet_state == 'shoot':
            self.shoot_bullet()
            self.bullet_y -= self.bullet_speed
        # Once the bullet hits the end of our game it resets to allow the user to shoot multiple bullets
        if self.bullet_y < 0:
            self.bullet_y = self.player_y
            self.bullet_state = 'reloaded'

        pygame.display.flip()

    # Draws bullet
    def shoot_bullet(self):
        pygame.draw.rect(self.screen, 'white', (self.bullet_x + 10, self.bullet_y + 5, 20, 20))

    def run(self):
        while True:
            self.loop()


if __name__ == '__main__':
    game = DemoGame()
    game.run()
