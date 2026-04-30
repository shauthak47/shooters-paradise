"""
Source used https://www.youtube.com/watch?v=8GF6O6vNXCc&list=PLhTjy8cBISEo3SzET7Fc3-b4miKWp41yX&pp=0gcJCbcEOCosWNin
Working together with Colin Skwirut
"""

import pygame
import math
import random
import os


class DemoGame:
    width = 1200
    height = 800
    screen = pygame.display.set_mode((width, height))

    def __init__(self):
        self.width = 1200
        self.height = 800

        # Initialize PyGame
        pygame.init()
        pygame.display.set_caption("Shooter's Paradise")
        pygame.clock = pygame.time.Clock()

        self.game_state = 'Paused'

        self.background = pygame.image.load(os.path.join('sfx', 'shooters_paradise_bg.jpg'))

        self.player_width = 50
        self.player_height = 60
        self.player_x = self.width // 2 - self.player_width // 2
        self.player_y = self.height - self.player_height - 10
        self.player_speed = 2
        self.lives = 0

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
        DemoGame.screen.blit(self.background, (0, 0))
        DemoGame.screen.blit(pygame.image.load(os.path.join('sfx', 'spaceship.png')), (self.player_x, self.player_y))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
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
        DemoGame.screen.blit(score, (0, 775))
        lives = pygame.font.Font.render(text_font, 'Lives ' + str(self.lives), False, 'White')
        DemoGame.screen.blit(lives, (1100, 775))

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
        # Once the bullet hits the end of our game it resets to allow the user to
        # shoot multiple bullets by changing the bullet state
        if self.bullet_y < 0:
            self.bullet_y = self.player_y
            self.bullet_state = 'reloaded'

        #Enemy movement, checks using the dimensions of the screen then
        #flips the sign of the enemy speed to reverse movement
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

        # Redraws our enemy in a random position if it is collided with by a bullet
        collision = self.collision()
        if collision:
            self.enemy_x = random.randint(100, 1100)
            self.enemy_y = random.randint(50, 400)
        pygame.display.flip()

        self.fps.tick(60)

    # Draws bullet
    def shoot_bullet(self):
        self.bullet_state = 'shoot'
        pygame.draw.rect(DemoGame.screen, 'white', (self.bullet_x + 10, self.bullet_y + 5, 20, 20))

    # Draws enemy
    def draw_enemy(self):
        pygame.draw.rect(DemoGame.screen, (255, 0, 0),
                         (self.enemy_x, self.enemy_y, self.enemy_width, self.enemy_height))

    def collision(self):
        distance = math.sqrt(((self.enemy_x - self.bullet_x) ** 2) + ((self.enemy_y - self.bullet_y) ** 2))
        if distance < 27 and self.enemy_y < self.player_y - 40:
            self.collide_sfx.play()
            # After colliding with enemy it sets the bullet back to reloaded and adds 1 to the score
            self.bullet_state = 'reloaded'
            self.bullet_y = self.player_y
            self.score += 1
            # Ensures that our enemy speed is always getting faster
            if self.enemy_speed < 0:
                self.enemy_speed -= 3
            else:
                self.enemy_speed += 3
            return True
        else:
            return False

    def game_over(self):
        DemoGame.screen.fill((0, 0, 0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return False
                if event.key == pygame.K_q:
                    quit()
        # Draws game over screen and continues to do so until user pushes corresponding key
        game_over_font = pygame.font.SysFont(None, 100)
        image_1 = pygame.font.Font.render(game_over_font, 'GAME OVER', False, 'White')
        image_2 = pygame.font.Font.render(game_over_font, 'PRESS R TO RESTART', False, 'White')
        image_3 = pygame.font.Font.render(game_over_font, 'PRESS Q TO QUIT', False, 'White')
        DemoGame.screen.blit(image_1, (380, 225))
        DemoGame.screen.blit(image_2, (220, 325))
        DemoGame.screen.blit(image_3, (287, 425))
        pygame.display.flip()
        return True

    def run(self):
        # Continues to run loop until lives are at 0, then waits for game_over to return false or quit
        # If the player restarts, then it resets the lives and breaks the game_over loop
        while True:
            self.loop()
            if self.lives == 0:
                while self.game_over():
                    self.game_over()
                self.lives = 3


if __name__ == '__main__':
    game = DemoGame()
    game.run()
