"""Game loop, input handling, and round state."""

from enum import Enum, auto

import pygame

from .assets import Assets
from .entities import Enemy, Player, Projectile


class GameState(Enum):
    PLAYING = auto()
    GAME_OVER = auto()


class Game:
    SIZE = (1200, 800)
    FPS = 60
    STARTING_LIVES = 1

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(self.SIZE)
        pygame.display.set_caption("Shooter's Paradise")
        self.arena = self.screen.get_rect()
        self.clock = pygame.time.Clock()
        self.assets = Assets()
        self.hud_font = pygame.font.Font(None, 40)
        self.title_font = pygame.font.Font(None, 100)
        self.projectile: Projectile | None = None
        self.reset_round()

    def reset_round(self):
        self.state = GameState.PLAYING
        self.score = 0
        self.lives = self.STARTING_LIVES
        self.player = Player(self.assets.spaceship, self.arena)
        self.enemy = Enemy(self.arena)
        self.projectile = None

    def run(self):
        try:
            while self.handle_events():
                if self.state is GameState.PLAYING:
                    self.update()
                self.draw()
                pygame.display.flip()
                self.clock.tick(self.FPS)
        finally:
            pygame.quit()

    def handle_events(self) -> bool:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type != pygame.KEYDOWN:
                continue
            if self.state is GameState.GAME_OVER:
                if event.key == pygame.K_q:
                    return False
                if event.key == pygame.K_r:
                    self.reset_round()
            elif event.key == pygame.K_SPACE and self.projectile is None:
                self.projectile = Projectile(self.player.rect.midtop)
                if self.assets.shot is not None:
                    self.assets.shot.play()
        return True

    def update(self):
        keys = pygame.key.get_pressed()
        self.player.move(keys[pygame.K_RIGHT] - keys[pygame.K_LEFT], self.arena)
        self.enemy.update(self.arena)

        if self.enemy.rect.top >= self.arena.bottom:
            self.lives -= 1
            if self.lives == 0:
                self.state = GameState.GAME_OVER
                return
            self.enemy.respawn(self.arena)

        if self.projectile is None:
            return
        self.projectile.update()
        if self.projectile.rect.colliderect(self.enemy.rect):
            self.projectile = None
            self.score += 1
            self.enemy.speed_up()
            self.enemy.respawn(self.arena)
            if self.assets.hit is not None:
                self.assets.hit.play()
        elif self.projectile.rect.bottom <= self.arena.top:
            self.projectile = None

    def draw(self):
        if self.state is GameState.GAME_OVER:
            self.screen.fill("black")
            title = self.title_font.render("GAME OVER", True, "white")
            score = self.hud_font.render(f"Final score: {self.score}", True, "white")
            controls = self.hud_font.render("R to restart   Q to quit", True, "white")
            for image, y in ((title, 295), (score, 385), (controls, 435)):
                self.screen.blit(image, image.get_rect(center=(self.arena.centerx, y)))
            return

        self.screen.blit(self.assets.background, (0, 0))
        self.player.draw(self.screen)
        self.enemy.draw(self.screen)
        if self.projectile is not None:
            self.projectile.draw(self.screen)
        score = self.hud_font.render(f"Score {self.score}", True, "white")
        lives = self.hud_font.render(f"Lives {self.lives}", True, "white")
        self.screen.blit(score, score.get_rect(bottomleft=(12, self.arena.bottom - 8)))
        self.screen.blit(
            lives, lives.get_rect(bottomright=(self.arena.right - 12, self.arena.bottom - 8))
        )
