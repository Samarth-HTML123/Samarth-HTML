import random
import pygame

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pet Food Collection Game")
clock = pygame.time.Clock()

try:
    bg_image = pygame.image.load("background.png").convert()
    bg_image = pygame.transform.scale(bg_image, (WIDTH, HEIGHT))
except FileNotFoundError:
    bg_image = pygame.Surface((WIDTH, HEIGHT))
    bg_image.fill((135, 206, 235))
    pygame.draw.rect(bg_image, (100, 200, 100), (0, HEIGHT - 150, WIDTH, 150))

font = pygame.font.SysFont("comicsansms", 36, bold=True)


class Pet(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 50), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (180, 110, 60), (25, 28), 20)
        pygame.draw.circle(self.image, (130, 75, 35), (10, 12), 8)
        pygame.draw.circle(self.image, (130, 75, 35), (40, 12), 8)
        pygame.draw.circle(self.image, (0, 0, 0), (19, 24), 3)
        pygame.draw.circle(self.image, (0, 0, 0), (31, 24), 3)
        pygame.draw.circle(self.image, (0, 0, 0), (25, 31), 4)
        self.rect = self.image.get_rect(center=(WIDTH // 2, HEIGHT // 2))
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


class Food(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((26, 26), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (255, 140, 0), (13, 13), 11)
        pygame.draw.circle(self.image, (255, 200, 80), (10, 10), 4)
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(30, WIDTH - 56)
        self.rect.y = random.randint(30, HEIGHT - 56)


all_sprites = pygame.sprite.Group()
food_group = pygame.sprite.Group()

pet = Pet()
all_sprites.add(pet)

for _ in range(8):
    food = Food()
    all_sprites.add(food)
    food_group.add(food)

running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    all_sprites.update()

    pygame.sprite.spritecollide(pet, food_group, True)

    screen.blit(bg_image, (0, 0))
    all_sprites.draw(screen)

    if len(food_group) == 0:
        win_text = font.render("All Food Collected! You Win!", True, (255, 255, 255))
        text_rect = win_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(win_text, text_rect)

    pygame.display.flip()

pygame.quit()
