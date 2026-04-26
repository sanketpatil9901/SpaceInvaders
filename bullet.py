import pygame

class Bullet:
    def __init__(self):
        self.x = 0
        self.y = 500

        self.width = 8
        self.height = 30  # vertical bullet

        self.speed = 7
        self.state = "ready"

        image = pygame.image.load("assets/bullet.png")
        self.image = pygame.transform.scale(image, (self.width, self.height))

    def fire(self, x, y):
        if self.state == "ready":
            self.x = x
            self.y = y
            self.state = "fire"

    def move(self):
        if self.state == "fire":
            self.y -= self.speed
            if self.y <= 0:
                self.state = "ready"

    def draw(self, screen):
        if self.state == "fire":
            screen.blit(self.image, (self.x - self.width // 2, self.y))