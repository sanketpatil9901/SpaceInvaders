import pygame
from player import Player
from enemy import Enemy
from bullet import Bullet
from utils import is_collision
from settings import *

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invaders")

# Load and scale background
background = pygame.image.load("assets/background.png")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

player = Player()
bullet = Bullet()
enemies = [Enemy() for _ in range(ENEMY_COUNT)]

score = 0
font = pygame.font.Font(None, 36)

running = True

while running:
    screen.blit(background, (0, 0))  # draw background first

    # ---------------- EVENTS ----------------
    direction = 0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Fire only on key press (not hold)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullet.fire(player.x + player.width // 2, player.y)

    # Continuous movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        direction = -1
    if keys[pygame.K_RIGHT]:
        direction = 1

    # ---------------- UPDATE ----------------
    player.move(direction)
    bullet.move()

    for enemy in enemies:
        enemy.move()

        # Collision
        if is_collision(enemy, bullet):
            bullet.state = "ready"
            bullet.y = player.y
            enemy.__init__()
            score += 1

        # Game Over
        if enemy.y > 450:
            running = False

    # ---------------- DRAW ----------------
    player.draw(screen)
    bullet.draw(screen)

    for enemy in enemies:
        enemy.draw(screen)

    # Score display
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    pygame.display.update()

pygame.quit()