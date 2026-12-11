"""Moving objects and their on-screen bounds."""

import random

import pygame


class Player:
    SPEED = 9

    def __init__(self, image: pygame.Surface, arena: pygame.Rect):
        self.image = image
        self.rect = image.get_rect(midbottom=(arena.centerx, arena.bottom - 20))

    def move(self, direction: int, arena: pygame.Rect):
        self.rect.x += direction * self.SPEED
        self.rect.clamp_ip(arena)

    def draw(self, screen: pygame.Surface):
        screen.blit(self.image, self.rect)


class Enemy:
    BASE_SPEED = 8
    SPEED_INCREASE = 3
    DROP = 50

    def __init__(self, arena: pygame.Rect):
        self.rect = pygame.Rect(0, 0, 50, 60)
        self.velocity = self.BASE_SPEED
        self.respawn(arena)

    def respawn(self, arena: pygame.Rect):
        self.rect.x = random.randint(arena.left + 100, arena.right - 100)
        self.rect.y = random.randint(arena.top + 50, arena.centery)

    def speed_up(self):
        direction = 1 if self.velocity > 0 else -1
        self.velocity += direction * self.SPEED_INCREASE

    def update(self, arena: pygame.Rect):
        self.rect.x += self.velocity
        if self.rect.left <= arena.left or self.rect.right >= arena.right:
            self.rect.x = max(arena.left, min(self.rect.x, arena.right - self.rect.width))
            self.velocity = -self.velocity
            self.rect.y += self.DROP

    def draw(self, screen: pygame.Surface):
        pygame.draw.rect(screen, "red", self.rect)


class Projectile:
    SPEED = 10

    def __init__(self, origin: tuple[int, int]):
        self.rect = pygame.Rect(0, 0, 20, 20)
        self.rect.midbottom = origin

    def update(self):
        self.rect.y -= self.SPEED

    def draw(self, screen: pygame.Surface):
        pygame.draw.rect(screen, "white", self.rect)
