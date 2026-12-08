import pygame

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Sprite Adventure")
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
DARK_BG = (20, 24, 38)
RED = (255, 70, 70)
GREEN = (50, 220, 120)
BLUE = (60, 160, 255)
YELLOW = (255, 220, 50)
PURPLE = (180, 90, 255)

font = pygame.font.SysFont("arial", 22, bold=True)

sprite_rect = pygame.Rect(375, 275, 50, 50)
sprite_color = WHITE
speed = 6

running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        sprite_rect.x -= speed
    if keys[pygame.K_RIGHT]:
        sprite_rect.x += speed
    if keys[pygame.K_UP]:
        sprite_rect.y -= speed
    if keys[pygame.K_DOWN]:
        sprite_rect.y += speed

    if sprite_rect.left <= 0:
        sprite_rect.left = 0
        sprite_color = RED
    if sprite_rect.right >= WIDTH:
        sprite_rect.right = WIDTH
        sprite_color = GREEN
    if sprite_rect.top <= 0:
        sprite_rect.top = 0
        sprite_color = BLUE
    if sprite_rect.bottom >= HEIGHT:
        sprite_rect.bottom = HEIGHT
        sprite_color = YELLOW

    screen.fill(DARK_BG)

    pygame.draw.rect(screen, PURPLE, (40, 40, 120, 70))
    pygame.draw.rect(screen, PURPLE, (40, 130, 120, 70), 4)

    pygame.draw.circle(screen, BLUE, (WIDTH - 100, 75), 35)
    pygame.draw.circle(screen, BLUE, (WIDTH - 100, 165), 35, 4)

    solid_label = font.render("Solid", True, WHITE)
    outline_label = font.render("Outlined", True, WHITE)
    screen.blit(solid_label, (75, 15))
    screen.blit(outline_label, (58, 208))

    pygame.draw.rect(screen, sprite_color, sprite_rect)

    pygame.display.flip()

pygame.quit()
