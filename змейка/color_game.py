import pygame
import sys
import random

# Настройки окна
WIDTH, HEIGHT = 600, 400
CELL_SIZE = 20
GRID_WIDTH = WIDTH // CELL_SIZE
GRID_HEIGHT = HEIGHT // CELL_SIZE

# Цвета
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Инициализация
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 48)

# Функция отображения текста
def draw_text(text, color, x, y):
    text_surface = font.render(text, True, color)
    rect = text_surface.get_rect(center=(x, y))
    screen.blit(text_surface, rect)

# Функция появления еды
def random_food():
    return [random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1)]

def main():
    snake = [[5, 5]]
    direction = [1, 0]
    food = random_food()
    running = True
    game_over = False

    while running:
        clock.tick(10)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Управление
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP] and direction != [0, 1]:
            direction = [0, -1]
        elif keys[pygame.K_DOWN] and direction != [0, -1]:
            direction = [0, 1]
        elif keys[pygame.K_LEFT] and direction != [1, 0]:
            direction = [-1, 0]
        elif keys[pygame.K_RIGHT] and direction != [-1, 0]:
            direction = [1, 0]

        if not game_over:
            # Движение змейки
            new_head = [snake[0][0] + direction[0], snake[0][1] + direction[1]]

            # Проверка на столкновение со стеной или собой
            if (
                new_head in snake
                or new_head[0] < 0 or new_head[0] >= GRID_WIDTH
                or new_head[1] < 0 or new_head[1] >= GRID_HEIGHT
            ):
                game_over = True

            snake.insert(0, new_head)

            # Поедание еды
            if new_head == food:
                food = random_food()
            else:
                snake.pop()

        # Отрисовка
        screen.fill(BLACK)

        for segment in snake:
            pygame.draw.rect(screen, GREEN, (segment[0]*CELL_SIZE, segment[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE))

        pygame.draw.rect(screen, RED, (food[0]*CELL_SIZE, food[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE))

        if game_over:
            draw_text("GAME OVER", RED, WIDTH // 2, HEIGHT // 2)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


    
if __name__ == "__main__":
    main()