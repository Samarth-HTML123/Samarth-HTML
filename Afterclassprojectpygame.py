import random
import pygame

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invader - Level Up")
clock = pygame.time.Clock()

# Colors
BLACK = (15, 15, 30)
WHITE = (255, 255, 255)
CYAN = (0, 220, 255)
RED = (255, 70, 70)
YELLOW = (255, 230, 0)
GREEN = (50, 255, 100)

# Fonts
font = pygame.font.SysFont("arial", 28, bold=True)
big_font = pygame.font.SysFont("arial", 54, bold=True)


def create_rocket_surface(width, height):
    """Creates a rocket sprite surface (used for both player and life icons)."""
    surf = pygame.Surface((width, height), pygame.SRCALPHA)
    # Main body
    pygame.draw.polygon(
        surf, CYAN, [(width // 2, 0), (width, height), (0, height)]
    )
    # Cockpit
    pygame.draw.circle(
        surf, WHITE, (width // 2, int(height * 0.6)), max(2, width // 6)
    )
    return surf


# Player settings
player_w, player_h = 50, 50
player_img = create_rocket_surface(player_w, player_h)
life_img = create_rocket_surface(25, 25)  # Small rocket for lives display
player_x = WIDTH // 2 - player_w // 2
player_y = HEIGHT - 70
base_player_speed = 6

# Bullet settings
bullets = []
bullet_w, bullet_h = 6, 16
base_bullet_speed = 8

# Enemy settings
enemies = []
enemy_w, enemy_h = 40, 35
base_enemy_speed = 2
SPAWN_ENEMY = pygame.USEREVENT + 1
pygame.time.set_timer(SPAWN_ENEMY, 1000)

# Game stats
score = 0
lives = 3
level = 1
level_up_timer = 0  # Controls how long the "LEVEL UP!" text stays on screen

running = True
while running:
    clock.tick(60)
    screen.fill(BLACK)

    # Calculate current speeds based on level
    player_speed = base_player_speed + (level - 1) * 1.5
    bullet_speed = base_bullet_speed + (level - 1) * 2
    enemy_speed = base_enemy_speed + (level - 1) * 0.8

    # 1. Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == SPAWN_ENEMY and lives > 0:
            ex = random.randint(20, WIDTH - enemy_w - 20)
            enemies.append(pygame.Rect(ex, -enemy_h, enemy_w, enemy_h))

        if event.type == pygame.KEYDOWN and lives > 0:
            if event.key == pygame.K_SPACE:
                bx = player_x + player_w // 2 - bullet_w // 2
                by = player_y
                bullets.append(pygame.Rect(bx, by, bullet_w, bullet_h))

    if lives > 0:
        # 2. Player Movement (Arrow keys + A and D keys)
        keys = pygame.key.get_pressed()
        if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and player_x > 0:
            player_x -= player_speed
        if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and (
            player_x < WIDTH - player_w
        ):
            player_x += player_speed

        player_rect = pygame.Rect(player_x, player_y, player_w, player_h)

        # 3. Update Bullets
        for bullet in bullets[:]:
            bullet.y -= bullet_speed
            if bullet.bottom < 0:
                bullets.remove(bullet)

        # 4. Update Enemies & Collisions
        for enemy in enemies[:]:
            enemy.y += enemy_speed

            # Check if enemy hits player or reaches bottom
            if enemy.colliderect(player_rect) or enemy.top > HEIGHT:
                enemies.remove(enemy)
                lives -= 1
                continue

            # Check if bullet hits enemy
            for bullet in bullets[:]:
                if enemy.colliderect(bullet):
                    enemies.remove(enemy)
                    bullets.remove(bullet)
                    score += 1

                    # Level up every 5 points
                    if score % 5 == 0:
                        level += 1
                        level_up_timer = 90  # Show text for 1.5 seconds (90 frames)
                    break

        # 5. Draw Game Objects
        screen.blit(player_img, (player_x, player_y))

        for bullet in bullets:
            pygame.draw.rect(screen, YELLOW, bullet)

        for enemy in enemies:
            pygame.draw.rect(screen, RED, enemy, border_radius=6)

        # 6. Draw UI (Score, Level, and Small Rockets for Lives)
        score_text = font.render(f"Score: {score}", True, WHITE)
        level_text = font.render(f"Level: {level}", True, GREEN)
        screen.blit(score_text, (15, 15))
        screen.blit(level_text, (15, 50))

        # Draw small rockets in top-right corner for remaining lives
        for i in range(lives):
            screen.blit(life_img, (WIDTH - 40 - (i * 35), 18))

        # Show LEVEL text when leveling up
        if level_up_timer > 0:
            banner = big_font.render(f"LEVEL {level}!", True, YELLOW)
            banner_rect = banner.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            screen.blit(banner, banner_rect)
            level_up_timer -= 1

    else:
        # Game Over screen
        over_text = big_font.render("GAME OVER", True, RED)
        final_score = font.render(
            f"Final Score: {score} | Level: {level}", True, WHITE
        )
        screen.blit(
            over_text, over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30))
        )
        screen.blit(
            final_score,
            final_score.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 30)),
        )

    pygame.display.flip()

pygame.quit()
