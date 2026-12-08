import random
import pygame

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Smart Traffic Signal Simulator")
clock = pygame.time.Clock()

BOUNDARY_HIT_EVENT = pygame.USEREVENT + 1

CAR_COLORS = [
    (0, 180, 255),
    (255, 100, 50),
    (180, 70, 255),
    (255, 220, 0),
    (50, 220, 150),
]

SIGNAL_STATES = ["RED", "YELLOW", "GREEN"]
signal_index = 2


class Car(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()
        self.color = CAR_COLORS[0]
        self.image = pygame.Surface((90, 45), pygame.SRCALPHA)
        self.draw_car()
        self.rect = self.image.get_rect(center=(WIDTH // 2, 430))
        self.velocity_x = 5

    def draw_car(self):
        self.image.fill((0, 0, 0, 0))
        pygame.draw.rect(self.image, self.color, (0, 15, 90, 20), border_radius=6)
        pygame.draw.rect(self.image, self.color, (18, 2, 50, 16), border_radius=5)
        pygame.draw.circle(self.image, (25, 25, 25), (20, 36), 8)
        pygame.draw.circle(self.image, (25, 25, 25), (70, 36), 8)

    def change_color(self):
        choices = [c for c in CAR_COLORS if c != self.color]
        self.color = random.choice(choices)
        self.draw_car()

    def update(self):
        self.rect.x += self.velocity_x
        if self.rect.right >= WIDTH:
            self.rect.right = WIDTH
            self.velocity_x = -self.velocity_x
            pygame.event.post(pygame.event.Event(BOUNDARY_HIT_EVENT))
        elif self.rect.left <= 0:
            self.rect.left = 0
            self.velocity_x = -self.velocity_x
            pygame.event.post(pygame.event.Event(BOUNDARY_HIT_EVENT))


def draw_traffic_signal(surface, current_state):
    pygame.draw.rect(surface, (40, 40, 40), (365, 60, 70, 190), border_radius=12)
    pygame.draw.rect(surface, (70, 70, 70), (393, 250, 14, 100))

    red_color = (255, 40, 40) if current_state == "RED" else (90, 20, 20)
    yellow_color = (255, 220, 0) if current_state == "YELLOW" else (90, 80, 10)
    green_color = (40, 230, 80) if current_state == "GREEN" else (15, 80, 30)

    pygame.draw.circle(surface, red_color, (400, 100), 22)
    pygame.draw.circle(surface, yellow_color, (400, 155), 22)
    pygame.draw.circle(surface, green_color, (400, 210), 22)


all_sprites = pygame.sprite.Group()
car = Car()
all_sprites.add(car)

running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == BOUNDARY_HIT_EVENT:
            car.change_color()
            signal_index = (signal_index + 1) % len(SIGNAL_STATES)

    all_sprites.update()

    screen.fill((135, 206, 235))
    pygame.draw.rect(screen, (60, 179, 113), (0, 350, WIDTH, 250))
    pygame.draw.rect(screen, (50, 50, 55), (0, 380, WIDTH, 100))
    for x in range(0, WIDTH, 80):
        pygame.draw.rect(screen, (255, 255, 255), (x + 15, 427, 45, 6))

    draw_traffic_signal(screen, SIGNAL_STATES[signal_index])
    all_sprites.draw(screen)

    pygame.display.flip()

pygame.quit()
