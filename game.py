import pygame
import random
import sys

# -------------------- Setup --------------------
pygame.init()
WIDTH, HEIGHT = 600, 400
CELL_SIZE = 20
ROWS, COLS = HEIGHT // CELL_SIZE, WIDTH // CELL_SIZE

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI Snake Game")

clock = pygame.time.Clock()
FONT = pygame.font.SysFont("Arial", 20)

# -------------------- Colors --------------------
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# -------------------- Snake & Food --------------------
snake = [(COLS//2, ROWS//2)]
direction = (0, -1)  # start moving up
food = (random.randint(0, COLS-1), random.randint(0, ROWS-1))

score = 0

# -------------------- AI Logic --------------------
def get_next_move(snake, food):
    head_x, head_y = snake[0]
    food_x, food_y = food

    # Simple AI: move towards food
    dx = 0
    dy = 0
    if head_x < food_x:
        dx = 1
    elif head_x > food_x:
        dx = -1
    elif head_y < food_y:
        dy = 1
    elif head_y > food_y:
        dy = -1
    return (dx, dy)

# -------------------- Game Loop --------------------
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # AI decides direction
    direction = get_next_move(snake, food)

    # Move snake
    new_head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
    snake.insert(0, new_head)

    # Check food collision
    if snake[0] == food:
        score += 1
        while True:
            food = (random.randint(0, COLS-1), random.randint(0, ROWS-1))
            if food not in snake:
                break
    else:
        snake.pop()

    # Check collisions
    if (snake[0][0] < 0 or snake[0][0] >= COLS or
        snake[0][1] < 0 or snake[0][1] >= ROWS or
        snake[0] in snake[1:]):
        print(f"Game Over! Score: {score}")
        pygame.quit()
        sys.exit()

    # -------------------- Draw --------------------
    screen.fill(BLACK)

    # Draw food
    pygame.draw.rect(screen, RED, (food[0]*CELL_SIZE, food[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE))

    # Draw snake
    for segment in snake:
        pygame.draw.rect(screen, GREEN, (segment[0]*CELL_SIZE, segment[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE))

    # Draw score
    score_text = FONT.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(10)  # Speed of the game
