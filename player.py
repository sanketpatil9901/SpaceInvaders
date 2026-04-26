import pygame
from settings import WIDTH

class Player:
    def __init__(self):
        self.x = WIDTH // 2
        self.y = 500
        self.speed = 1
        self.width = 50
        self.height = 30
        image = pygame.image.load("assets/player.png")
        self.image = pygame.transform.scale(image, (self.width, self.height))

    def move(self, direction):
        self.x += direction * self.speed
        self.x = max(0, min(self.x, WIDTH - self.width))

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))