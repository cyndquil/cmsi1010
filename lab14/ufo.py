"""A flying-saucer animation with day/night scenery and changing speeds."""
from dataclasses import dataclass
from pathlib import Path
import random

import pygame

WIDTH, HEIGHT = 1000, 700
FPS = 60
GRASS_TOP = 560
SPEED_CHANGE = pygame.USEREVENT + 1
SPEED_CHANGE_MS = 2500
OUTPUT_DIR = Path(__file__).resolve().parent
UFO_COLORS = [(243, 161, 197), (180, 166, 232), (152, 206, 222),
              (246, 209, 129), (164, 220, 189)]


@dataclass
class UFO:
    x: float
    y: float
    width: int = 100
    height: int = 30
    color: tuple = (180, 166, 232)
    speed: float = 90  # Pixels per second, rather than pixels per frame.

    def move(self, seconds):
        self.x += self.speed * seconds
        if self.x > WIDTH:
            self.x = -self.width

    def draw(self, surface):
        body = pygame.Rect(round(self.x), round(self.y), self.width, self.height)
        dome = pygame.Rect(round(self.x + self.width / 4),
                           round(self.y - self.height / 2),
                           self.width // 2, self.height)
        pygame.draw.ellipse(surface, (216, 245, 255), dome)
        pygame.draw.ellipse(surface, (83, 67, 104), dome, 2)
        pygame.draw.ellipse(surface, self.color, body)
        pygame.draw.ellipse(surface, (83, 67, 104), body, 2)
        # Three little lights scale with the saucer size.
        for part in (0.25, 0.5, 0.75):
            pygame.draw.circle(surface, (255, 247, 180),
                               (round(self.x + self.width * part),
                                round(self.y + self.height * 0.65)),
                               max(2, self.height // 9))


def create_ufos(rng=None):
    rng = random if rng is None else rng
    widths = [30, 55, 80, 110, 150, 210] * 2
    return [UFO(x=rng.randint(-width, WIDTH - width),
                y=110 + (index % 5) * 82 + rng.randint(-15, 15),
                width=width, height=max(12, width // 3),
                color=UFO_COLORS[index % len(UFO_COLORS)],
                speed=rng.uniform(45, 175))
            for index, width in enumerate(widths)]


def randomize_speed(ufos, rng=None):
    """Change one random UFO's speed; the others keep their speeds."""
    rng = random if rng is None else rng
    if ufos:
        chosen = rng.choice(ufos)
        chosen.speed = rng.uniform(45, 175)


def draw_cloud(surface, x, y, color):
    for dx, dy, radius in ((0, 8, 22), (28, 0, 29), (57, 9, 22)):
        pygame.draw.circle(surface, color, (x + dx, y + dy), radius)
    pygame.draw.rect(surface, color, (x, y + 7, 57, 23))


def draw_tree(surface, x, ground, size, night):
    trunk = (104, 71, 86) if night else (124, 81, 63)
    leaves = (68, 99, 103) if night else (121, 176, 124)
    pygame.draw.rect(surface, trunk, (x - size // 8, ground - size,
                                     size // 4, size))
    for dx, dy in ((-size // 3, 0), (size // 3, 0), (0, -size // 3)):
        pygame.draw.circle(surface, leaves, (x + dx, ground - size + dy),
                           size // 2)


def draw_scene(surface, ufos, stars, night=True, paused=False):
    surface.fill((0, 0, 0) if night else (203, 237, 250))
    if night:
        for x, y, radius in stars:
            pygame.draw.circle(surface, (255, 245, 198), (x, y), radius)
        pygame.draw.circle(surface, (241, 239, 246), (885, 100), 48)
        pygame.draw.circle(surface, (216, 214, 230), (870, 90), 10)
        pygame.draw.circle(surface, (216, 214, 230), (902, 116), 7)
    else:
        pygame.draw.circle(surface, (255, 211, 92), (885, 100), 48)

    cloud_color = (67, 60, 92) if night else (255, 252, 249)
    for x, y in ((90, 85), (390, 165), (670, 72)):
        draw_cloud(surface, x, y, cloud_color)

    pygame.draw.rect(surface, (48, 65, 67) if night else (159, 196, 132),
                     (0, GRASS_TOP, WIDTH, HEIGHT - GRASS_TOP))
    for x, size in ((50, 65), (230, 90), (500, 70), (760, 100), (940, 60)):
        draw_tree(surface, x, 615, size, night)
    for ufo in ufos:
        ufo.draw(surface)

    font = pygame.font.Font(None, 26)
    color = (255, 235, 246) if night else (67, 43, 74)
    title = font.render("Alien Invasion - a little pastel fleet", True, color)
    surface.blit(title, (20, 18))
    text = "N: day/night   Space: pause   S: save   Esc: quit"
    surface.blit(font.render(text, True, color), (20, HEIGHT - 48))
    if paused:
        surface.blit(font.render("PAUSED", True, color), (WIDTH - 110, HEIGHT - 48))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Alien Invasion")
    clock = pygame.time.Clock()
    ufos = create_ufos()
    stars = [(random.randint(10, WIDTH - 10), random.randint(65, GRASS_TOP - 30),
              random.choice((1, 1, 2))) for _ in range(70)]
    night, paused, running = True, False, True
    # A repeating custom event arrives every 2.5 seconds.
    pygame.time.set_timer(SPEED_CHANGE, SPEED_CHANGE_MS)
    while running:
        seconds = min(clock.tick(FPS) / 1000, 0.05)
        save_requested = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == SPEED_CHANGE and not paused:
                randomize_speed(ufos)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_n:
                    night = not night
                elif event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_s:
                    save_requested = True
        if not running:
            break
        if not paused:
            for ufo in ufos:
                ufo.move(seconds)
        draw_scene(screen, ufos, stars, night, paused)
        if save_requested:
            filename = OUTPUT_DIR / "my_ufo_scene.png"
            pygame.image.save(screen, str(filename))
            print(f"Saved {filename}")
        pygame.display.flip()
    pygame.time.set_timer(SPEED_CHANGE, 0)
    pygame.quit()


if __name__ == "__main__":
    main()
