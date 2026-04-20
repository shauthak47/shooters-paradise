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

        self.enemy_width = 50
        self.enemy_height = 60
        self.enemy_x = random.randint(100,1100)
        self.enemy_y = random.randint(50,400)
        self.enemy_speed = 1
        self.enemy_state = 'on screen'
        self.enemy_direction = 'left'

        self.bullet_x = 0
        self.bullet_y = self.player_y
        self.bullet_speed = 1
        self.bullet_state = 'reloaded'

    def loop(self):
        self.screen.fill((0, 0, 0))
        pygame.draw.rect(self.screen, (255, 255, 255),
                         (self.player_x, self.player_y, self.player_width, self.player_height))
        self.draw_enemy()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if self.bullet_state == 'reloaded':
                        self.bullet_x = self.player_x
                        self.shoot_bullet()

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

        if self.enemy_state == 'on screen' and self.enemy_y < 800:
            if self.enemy_x >5 and self.enemy_direction == 'left':
                self.enemy_x -= self.enemy_speed
                self.draw_enemy()
            elif self.enemy_x <= 5:
                self.enemy_y += 50
                self.enemy_x += self.enemy_speed
                self.draw_enemy()
                self.enemy_direction = 'right'
            elif self.enemy_x <1190 and self.enemy_direction == 'right':
                self.enemy_x += self.enemy_speed
                self.draw_enemy()
            elif self.enemy_x >= 1190:
                self.enemy_y += 50
                self.draw_enemy()
                self.enemy_direction = 'left'
            else:
                self.enemy_state = 'off screen'
        else:
            self.draw_enemy()
        print(self.enemy_state)
        pygame.display.flip()

    # Draws bullet
    def shoot_bullet(self):
        self.bullet_state = 'shoot'
        pygame.draw.rect(self.screen, 'white', (self.bullet_x + 10, self.bullet_y + 5, 20, 20))

    def draw_enemy(self):
        self.enemy_state = 'on screen'
        pygame.draw.rect(self.screen, (255, 0, 0),
                         (self.enemy_x, self.enemy_y, self.enemy_width, self.enemy_height))
    def run(self):
        while True:
            self.loop()


if __name__ == '__main__':
    game = DemoGame()
    game.run()
