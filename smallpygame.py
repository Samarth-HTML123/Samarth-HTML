import random
import pygame

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invader - Part 1")
clock = pygame.time.Clock()

# Colors
BLACK = (15, 15, 30)
WHITE = (255, 255, 255)
CYAN = (0, 220, 255)
RED = (255, 70, 70)

# Font
font = pygame.font.SysFont("arial", 28, bold=True)


# Player Sprite class
class Player(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 50), pygame.SRCALPHA)
        pygame.draw.polygon(self.image, CYAN, [(25, 0), (50, 50), (0, 50)])
        pygame.draw.circle(self.image, WHITE, (25, 30), 8)
        self.rect = self.image.get_rect(center=(WIDTH // 2, HEIGHT - 60))
        self.speed = 6

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
            self.rect.x += self.speed
        if keys[pygame.K_UP] and self.rect.top > 0:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] and self.rect.bottom < HEIGHT:
            self.rect.y += self.speed


# Enemy Sprite class
class Enemy(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 35))
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.move_to_random_place()

    def move_to_random_place(self):
        self.rect.x = random.randint(20, WIDTH - self.rect.width - 20)
        self.rect.y = random.randint(50, HEIGHT - 150)


# Create sprite groups
all_sprites = pygame.sprite.Group()
enemies = pygame.sprite.Group()

# Create 1 player
player = Player()
all_sprites.add(player)

# Create 7 enemies at random positions
for _ in range(7):
    enemy = Enemy()
    all_sprites.add(enemy)
    enemies.add(enemy)

score = 0
running = True

while running:
    clock.tick(60)

    # 1. Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. Update Player
    all_sprites.update()

    # 3. Check Collisions (Player touches an enemy)
    hit_enemies = pygame.sprite.spritecollide(player, enemies, False)
    for enemy in hit_enemies:
        score += 1
        enemy.move_to_random_place()

    # 4. Draw Everything
    screen.fill(BLACK)
    all_sprites.draw(screen)

    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (15, 15))

    pygame.display.flip()

pygame.quit()
