import pygame
import random

pygame.init()

CELL = 20
SIZE = 20
screen = pygame.display.set_mode((CELL * SIZE, CELL * SIZE))
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)


def new_food():
    while True:
        pos = (random.randint(0, SIZE - 1), random.randint(0, SIZE - 1))
        if pos not in snake:
            return pos


snake = [(10, 10), (9, 10), (8, 10)]
direction = (1, 0)
food = new_food()
score = 0
speed = 10  # клеток в секунду, растет с каждым яблоком
game_over = False
last_move = 0

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w and direction != (0, 1):
                direction = (0, -1)
            elif event.key == pygame.K_s and direction != (0, -1):
                direction = (0, 1)
            elif event.key == pygame.K_a and direction != (1, 0):
                direction = (-1, 0)
            elif event.key == pygame.K_d and direction != (-1, 0):
                direction = (1, 0)
            elif event.key == pygame.K_RETURN and game_over:
                snake = [(10, 10), (9, 10), (8, 10)]
                direction = (1, 0)
                score = 0
                speed = 10
                food = new_food()
                game_over = False

    now = pygame.time.get_ticks()
    if not game_over and now - last_move >= 1000 // speed:
        last_move = now
        head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
        if head[0] < 0 or head[0] >= SIZE or head[1] < 0 or head[1] >= SIZE or head in snake:
            game_over = True
        else:
            snake.insert(0, head)
            if head == food:
                score += 1
                speed = min(speed + 1, 20)
                food = new_food()
            else:
                snake.pop()

    screen.fill((25, 25, 30))
    for x, y in snake:
        pygame.draw.rect(screen, (0, 200, 80), (x * CELL, y * CELL, CELL, CELL))
    pygame.draw.rect(screen, (220, 50, 50), (food[0] * CELL, food[1] * CELL, CELL, CELL))
    screen.blit(font.render("Счет: " + str(score), True, (255, 255, 255)), (10, 10))
    if game_over:
        text = font.render("Game over! Press Enter", True, (255, 255, 255))
        screen.blit(text, ((CELL * SIZE - text.get_width()) // 2, (CELL * SIZE - text.get_height()) // 2))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
