import pygame

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Wildlife Information Display")
clock = pygame.time.Clock()

try:
    bg_image = pygame.image.load("background.png").convert()
    bg_image = pygame.transform.scale(bg_image, (WIDTH, HEIGHT))
except FileNotFoundError:
    bg_image = pygame.Surface((WIDTH, HEIGHT))
    bg_image.fill((34, 85, 51))
    pygame.draw.rect(bg_image, (135, 206, 235), (0, 0, WIDTH, 360))
    pygame.draw.circle(bg_image, (255, 223, 89), (680, 90), 45)

try:
    wildlife_image = pygame.image.load("wildlife.png").convert_alpha()
    wildlife_image = pygame.transform.scale(wildlife_image, (260, 260))
except FileNotFoundError:
    wildlife_image = pygame.Surface((260, 260), pygame.SRCALPHA)
    pygame.draw.circle(wildlife_image, (230, 126, 34), (130, 145), 85)
    pygame.draw.polygon(wildlife_image, (230, 126, 34), [(65, 95), (90, 25), (120, 75)])
    pygame.draw.polygon(wildlife_image, (230, 126, 34), [(195, 95), (170, 25), (140, 75)])
    pygame.draw.circle(wildlife_image, (255, 255, 255), (130, 165), 45)
    pygame.draw.circle(wildlife_image, (20, 20, 20), (105, 130), 8)
    pygame.draw.circle(wildlife_image, (20, 20, 20), (155, 130), 8)
    pygame.draw.circle(wildlife_image, (20, 20, 20), (130, 155), 10)

wildlife_rect = wildlife_image.get_rect(center=(WIDTH // 2, 260))

heading_font = pygame.font.SysFont("arial", 40, bold=True)
fact_font = pygame.font.SysFont("arial", 24)

heading_text = heading_font.render("Red Fox (Vulpes vulpes)", True, (255, 255, 255))
heading_rect = heading_text.get_rect(center=(WIDTH // 2, 60))

fact_line_1 = fact_font.render("Fact: Red foxes have a keen sense of hearing and can", True, (255, 255, 255))
fact_line_2 = fact_font.render("hear small animals digging underground from far away.", True, (255, 255, 255))
fact_rect_1 = fact_line_1.get_rect(center=(WIDTH // 2, 460))
fact_rect_2 = fact_line_2.get_rect(center=(WIDTH // 2, 495))

running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.blit(bg_image, (0, 0))
    screen.blit(wildlife_image, wildlife_rect)
    screen.blit(heading_text, heading_rect)
    screen.blit(fact_line_1, fact_rect_1)
    screen.blit(fact_line_2, fact_rect_2)

    pygame.display.flip()

pygame.quit()
