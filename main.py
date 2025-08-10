import pygame
import random
import sys


pygame.init()


WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dodge the Blocks")


WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Player setup
player_size = 50
player_x = WIDTH // 2 - player_size // 2
player_y = HEIGHT - player_size - 10
player_speed = 7

# Block setup
block_size = 50
block_speed = 5
blocks = []

# Score
score = 0
font = pygame.font.SysFont(None, 36)

# Clock
clock = pygame.time.Clock()

# Main game loop
running = True
while running:
    screen.fill(WHITE)

    # Event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Key presses
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_size:
        player_x += player_speed

    # Spawn new blocks randomly
    if random.randint(1, 20) == 1:  # 1 in 20 chance each frame
        blocks.append([random.randint(0, WIDTH - block_size), 0])

    # Move blocks
    for block in blocks[:]:
        block[1] += block_speed
        if block[1] > HEIGHT:
            blocks.remove(block)
            score += 1  # Increase score when a block passes

    # Collision detection
    player_rect = pygame.Rect(player_x, player_y, player_size, player_size)
    for block in blocks:
        block_rect = pygame.Rect(block[0], block[1], block_size, block_size)
        if player_rect.colliderect(block_rect):
            print("Game Over! Your score:", score)
            pygame.quit()
            sys.exit()

    # Draw player
    pygame.draw.rect(screen, BLUE, player_rect)

    # Draw blocks
    for block in blocks:
        pygame.draw.rect(screen, RED, (block[0], block[1], block_size, block_size))

    # Draw score
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    # Update display
    pygame.display.flip()
    clock.tick(30)

pygame.quit()
