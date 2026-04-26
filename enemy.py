import pygame
import random
from settings import WIDTH

class Enemy:
    def __init__(self):
        self.width = 40
        self.height = 30

        self.x = random.randint(0, WIDTH - self.width)
        self.y = random.randint(50, 150)

        self.speed = 0.6

        # Load + Resize image
        image = pygame.image.load("assets/enemy.png")
        self.image = pygame.transform.scale(image, (self.width, self.height))

    def move(self):
        self.x += self.speed
        if self.x <= 0 or self.x >= WIDTH - self.width:
            self.speed *= -1
            self.y += 40

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))