def is_collision(enemy, bullet):
    return abs(enemy.x - bullet.x) < 30 and abs(enemy.y - bullet.y) < 30