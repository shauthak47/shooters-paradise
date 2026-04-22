from tkinter import font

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
        self.lives = 3

        self.enemy_width = 50
        self.enemy_height = 60
        self.enemy_x = random.randint(100, 1100)
        self.enemy_y = random.randint(50, 400)
        self.enemy_speed = 6
        self.enemy_state = 'on screen'

        self.bullet_x = 0
        self.bullet_y = self.player_y
        self.bullet_speed = 2
        self.bullet_state = 'reloaded'

        self.score = 0

    def loop(self):
        self.screen.fill((0, 0, 0))
        pygame.draw.rect(self.screen, (255, 255, 255),
                         (self.player_x, self.player_y, self.player_width, self.player_height))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            elif self.lives == 0:
                break
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if self.bullet_state == 'reloaded':
                        self.bullet_x = self.player_x
                        self.shoot_bullet()
        text_font = pygame.font.SysFont(None, 40)
        image = pygame.font.Font.render(text_font, 'Score ' + str(self.score), False, 'White')
        self.screen.blit(image, (0, 775))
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

        # Beginning for loop of our enemy, currently only moves from top to bottom of screen
        if self.enemy_state == 'on screen':
            if self.enemy_x <= 5 and self.enemy_y <= 800:
                self.enemy_y += 50
                self.enemy_speed = self.enemy_speed * -1
            elif self.enemy_x >= 1190 and self.enemy_y <= 800:
                self.enemy_y += 50
                self.enemy_speed = self.enemy_speed * -1
            elif self.enemy_y > 800:
                #working here
                self.enemy_state = 'off screen'
                self.enemy_y = random.randint(50, 400)
                self.enemy_x = random.randint(100, 1100)
                self.enemy_state = 'on screen'

        self.enemy_x += self.enemy_speed
        self.draw_enemy()

        #Still working here
        self.collision()
        print(self.lives)
        pygame.display.flip()

    # Draws bullet
    def shoot_bullet(self):
        self.bullet_state = 'shoot'
        pygame.draw.rect(self.screen, 'white', (self.bullet_x + 10, self.bullet_y + 5, 20, 20))

    # Draws enemy
    def draw_enemy(self):
        pygame.draw.rect(self.screen, (255, 0, 0),
                         (self.enemy_x, self.enemy_y, self.enemy_width, self.enemy_height))

    def collision(self):
        distance = math.sqrt(((self.enemy_x - self.bullet_x) ** 2) + ((self.enemy_y - self.bullet_y) ** 2))
        if distance < 27:
            self.bullet_state = 'reloaded'
            self.bullet_y = self.player_y
            #Still working here
            self.score += 1
            self.enemy_y = random.randint(50, 400)
            self.enemy_x = random.randint(100, 1100)
            self.draw_enemy()
            return True
        else:
            return False

    def game_over(self):
        self.screen.fill((0, 0, 0))
        game_over_font = pygame.font.SysFont(None, 100)
        image = pygame.font.Font.render(game_over_font, 'GAME OVER', False, 'White')
        self.screen.blit(image, (600, 400))
    def run(self):
        while True:
            self.loop()


if __name__ == '__main__':
    game = DemoGame()
    game.run()
    #game.game_over()

