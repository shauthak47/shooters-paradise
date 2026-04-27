"""
Sources used https://www.youtube.com/watch?v=8GF6O6vNXCc&list=PLhTjy8cBISEo3SzET7Fc3-b4miKWp41yX&pp=0gcJCbcEOCosWNin
"""

import pygame
import math
from pygame.locals import *
import random
import time
import os


class DemoGame:

    def __init__(self):
        self.width = 1200
        self.height = 800

        # Initialize PyGame
        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Shooter's Paradise")
        pygame.clock = pygame.time.Clock()

        self.background = pygame.image.load(os.path.join('sfx','shooters_paradise_bg.jpg'))

        self.player_width = 50
        self.player_height = 60
        self.player_x = self.width // 2 - self.player_width // 2
        self.player_y = self.height - self.player_height - 10
        self.player_speed = 10
        self.lives = 1

        self.enemy_width = 50
        self.enemy_height = 60
        self.enemy_x = random.randint(100, 1100)
        self.enemy_y = random.randint(50, 400)
        self.enemy_speed = 8
        self.enemy_state = 'on screen'

        self.bullet_x = 0
        self.bullet_y = self.player_y
        self.bullet_speed = 10
        self.bullet_state = 'reloaded'

        self.fps = pygame.time.Clock()

        self.score = 0


        self.shoot_sfx = pygame.mixer.Sound(
            r'C:\Users\Mzzpv\OneDrive\Desktop\cpsc250l\lab13-s26\SFX\freesound_community-shoot-1-81135.mp3')
        self.collide_sfx = pygame.mixer.Sound(
            r'C:\Users\Mzzpv\OneDrive\Desktop\cpsc250l\lab13-s26\SFX\freesound_crunchpixstudio-explosion-408449.mp3')

    def loop(self):
        self.screen.blit(self.background,(0,0))
        self.screen.blit(pygame.image.load(os.path.join('sfx','spaceship.png')), (self.player_x,self.player_y))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if self.bullet_state == 'reloaded':
                        self.bullet_x = self.player_x
                        self.shoot_bullet()
                        self.shoot_sfx.play()

        # Draws our score and live counters
        text_font = pygame.font.SysFont(None, 40)
        score = pygame.font.Font.render(text_font, 'Score ' + str(self.score), False, 'White')
        self.screen.blit(score, (0, 775))
        lives = pygame.font.Font.render(text_font, 'Lives ' + str(self.lives), False, 'White')
        self.screen.blit(lives, (1100, 775))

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
                # working here
                self.enemy_state = 'off screen'
                self.lives -= 1
                self.enemy_y = random.randint(50, 400)
                self.enemy_x = random.randint(100, 1100)
                self.enemy_state = 'on screen'

        self.enemy_x += self.enemy_speed
        self.draw_enemy()

        # Still working here
        collision = self.collision()
        if collision:
            self.enemy_x = random.randint(100, 1100)
            self.enemy_y = random.randint(50, 400)
        pygame.display.flip()


        self.fps.tick(60)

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
        if distance < 27 and self.enemy_y < self.player_y - 40:
            self.collide_sfx.play()
            self.bullet_state = 'reloaded'
            self.bullet_y = self.player_y
            # Still working here
            self.score += 1
            self.enemy_speed += 2
            return True
        else:
            return False

    def game_over(self):
        self.screen.fill((0, 0, 0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            # if event.type == pygame.KEYDOWN:
            #     if event.key == pygame.K_r:
            #         return False
        game_over_font = pygame.font.SysFont(None, 100)
        image = pygame.font.Font.render(game_over_font, 'GAME OVER', False, 'White')
        self.screen.blit(image, (400, 400))
        pygame.display.flip()
        # -------------------------return True

    def run(self):
        while True:
            self.loop()
            if self.lives == 0:
                while True:
                    self.game_over()
            #         print(self.game_over())
            #     # self.lives = 1

            # create button to restart game


if __name__ == '__main__':
    game = DemoGame()
    game.run()
