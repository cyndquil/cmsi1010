"""A yellow airplane with an emoji face, based on the assignment's plane state machine.

Down: descend. Up near the runway: flare for landing. After touchdown,
Down lowers the nose, Enter brakes, Right starts accelerating, and Up at
full speed takes off. R resets the flight; Escape closes the window.
"""
from dataclasses import dataclass
from functools import lru_cache
import math
from pathlib import Path

import pygame

WIDTH, HEIGHT = 1100, 760
FPS = 60
TREE_SPACING = 180
MAX_PLANE_SPEED = 23
CRUISING_ALTITUDE = 205
GRASS_TOP = 545
RUNWAY_TOP = 625
SPRITE_SIZE = 100
SPRITE_WIDTH = 184
GROUND_LEVEL = RUNWAY_TOP - SPRITE_SIZE // 2
ASSET_DIR = Path(__file__).resolve().parent / "assets"
OUTPUT_DIR = Path(__file__).resolve().parent
SKY_COLOR = (155, 215, 250)
CLOUD_COLOR = (255, 255, 255)
GRASS_COLOR = (139, 195, 108)
SUN_COLOR = (255, 210, 60)
GOLD = (239, 189, 49)
INK = (0, 0, 0)


@dataclass
class Plane:
    x: float
    y: float
    state: str = "flying"
    speed: float = MAX_PLANE_SPEED
    rotation: float = 0
    target_rotation: float = 0
    score: int = 0
    landings: int = 0

    def handle_key(self, key):
        if key == pygame.K_DOWN and self.state == "flying":
            self.target_rotation = -0.2
            self.state = "descending"
        elif key == pygame.K_UP and self.state == "descending":
            self.target_rotation = 0.2
            if self.y < GROUND_LEVEL - 110:
                self.state = "rising"
            else:
                self.state = "landing"
        elif key == pygame.K_DOWN and self.state == "touching":
            self.target_rotation = 0
            self.state = "down"
        elif key == pygame.K_RETURN and self.state == "down":
            self.state = "braking"
        elif key == pygame.K_RIGHT and self.state == "stopped":
            self.state = "starting"
        elif (key == pygame.K_UP and self.state == "starting"
              and self.speed >= MAX_PLANE_SPEED):
            self.target_rotation = 0.2
            self.state = "rising"
        elif self.state in {"flying", "descending", "landing", "rising"}:
            if key == pygame.K_a:
                self.speed = max(6, self.speed - 2)
            elif key == pygame.K_d:
                self.speed = min(32, self.speed + 2)

    def move(self, seconds=1 / FPS):
        # Keep the starter's per-frame speeds while allowing elapsed-time motion.
        frames = seconds * FPS
        if self.state not in {"stopped", "crashed"}:
            self.x += self.speed * frames
        self.rotation += (self.target_rotation - self.rotation) * min(1, 8 * seconds)

        if self.state == "descending":
            self.y += self.speed * 0.1 * frames
            if self.y >= GROUND_LEVEL:
                self.y = GROUND_LEVEL
                self.state = "crashed"
                self.speed = 0
                self.score -= 50
        elif self.state == "landing":
            self.y += self.speed * 0.1 * frames
            if self.y >= GROUND_LEVEL:
                self.y = GROUND_LEVEL
                self.state = "touching"
                self.score += 100
                self.landings += 1
        elif self.state == "braking":
            self.speed = max(0, self.speed - 0.1 * frames)
            if self.speed == 0:
                self.state = "stopped"
        elif self.state == "starting":
            self.y = GROUND_LEVEL
            self.speed = min(MAX_PLANE_SPEED, self.speed + 0.1 * frames)
        elif self.state == "rising":
            self.y -= self.speed * 0.1 * frames
            if self.y <= CRUISING_ALTITUDE:
                self.y = CRUISING_ALTITUDE
                self.state = "flying"
                self.target_rotation = 0

    def draw(self, surface, sprite):
        if self.state == "crashed":
            # Tint every visible part red while preserving the sprite's alpha.
            sprite = sprite.copy()
            sprite.fill((255, 0, 0), special_flags=pygame.BLEND_RGB_MULT)
        # Pygame rotations use degrees, whereas our state uses radians.
        rotated = pygame.transform.rotozoom(sprite, math.degrees(self.rotation), 1)
        surface.blit(rotated, rotated.get_rect(center=(WIDTH // 2, round(self.y))))


def load_sprite():
    """Draw a yellow airplane and put the supplied emoji on its nose."""
    plane = pygame.Surface((SPRITE_WIDTH, SPRITE_SIZE), pygame.SRCALPHA)
    outline = (139, 99, 28)
    # Wings and tail are behind the rounded fuselage.
    pygame.draw.polygon(plane, (255, 214, 88),
                        [(58, 46), (87, 8), (105, 8), (97, 47)])
    pygame.draw.polygon(plane, (237, 176, 37),
                        [(66, 57), (99, 88), (116, 88), (99, 56)])
    pygame.draw.polygon(plane, (245, 191, 53),
                        [(12, 45), (8, 15), (23, 15), (43, 46)])
    pygame.draw.line(plane, outline, (49, 65), (49, 86), 3)
    pygame.draw.line(plane, outline, (133, 65), (133, 86), 3)
    for x in (49, 133):
        pygame.draw.circle(plane, outline, (x, 89), 7)
        pygame.draw.circle(plane, (255, 241, 178), (x, 89), 3)
    pygame.draw.ellipse(plane, (255, 225, 117), (10, 32, 173, 43))
    pygame.draw.ellipse(plane, outline, (10, 32, 173, 43), 2)
    pygame.draw.line(plane, (255, 247, 202), (34, 66), (130, 66), 3)
    for x in (49, 72, 95):
        pygame.draw.ellipse(plane, (255, 251, 225), (x, 41, 13, 13))
        pygame.draw.ellipse(plane, outline, (x, 41, 13, 13), 1)
    # The source JPEG stays unchanged. A circular display mask makes a face badge.
    picture = pygame.image.load(str(ASSET_DIR / "sparkly_emoji.jpeg"))
    picture = pygame.transform.smoothscale(picture, (54, 54))
    badge = pygame.Surface((54, 54), pygame.SRCALPHA)
    badge.blit(picture, (0, 0))
    mask = pygame.Surface((54, 54), pygame.SRCALPHA)
    pygame.draw.circle(mask, (255, 255, 255, 255), (27, 27), 27)
    badge.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    plane.blit(badge, (128, 25))
    pygame.draw.circle(plane, outline, (155, 52), 27, 2)
    return plane


def draw_sparkle(surface, x, y, size, color):
    pygame.draw.polygon(surface, color, [(x, y-size), (x+size//3, y-size//3),
                                       (x+size, y), (x+size//3, y+size//3),
                                       (x, y+size), (x-size//3, y+size//3),
                                       (x-size, y), (x-size//3, y-size//3)])


def draw_cloud(surface, x, y):
    for dx, dy, radius in ((0, 12, 26), (32, 0, 34), (68, 13, 27)):
        pygame.draw.circle(surface, CLOUD_COLOR, (x+dx, y+dy), radius)
    pygame.draw.rect(surface, CLOUD_COLOR, (x, y+10, 68, 28))


def draw_tree(surface, x, ground):
    pygame.draw.rect(surface, (148, 110, 51), (x-6, ground-24, 12, 24))
    for half_width, base, top, color in [
        (35, ground-18, ground-85, (38, 112, 65)),
        (28, ground-40, ground-105, (53, 144, 77)),
        (21, ground-64, ground-120, (80, 172, 96)),
    ]:
        pygame.draw.polygon(surface, color, [(x-half_width, base),
                                            (x+half_width, base), (x, top)])
    for dx, dy, color in [(-8, -80, (222, 80, 86)), (12, -66, (81, 156, 213)),
                           (-17, -45, (235, 124, 165)), (18, -33, (255, 245, 180))]:
        pygame.draw.circle(surface, color, (x+dx, ground+dy), 5)
        pygame.draw.circle(surface, (255, 255, 255), (x+dx-1, ground+dy-2), 1)
    draw_sparkle(surface, x, ground-120, 9, (247, 211, 112))


def next_instruction(plane):
    if plane.state == "flying":
        return "Ready, diva? Press DOWN to begin your descent."
    if plane.state == "descending":
        if plane.y >= GROUND_LEVEL - 110:
            return "UP NOW! Raise your nose for a soft landing."
        return "Descending... wait until you are closer to the runway, then UP."
    return {
        "landing": "Perfect flare! Hold steady for touchdown.",
        "touching": "Touchdown! Press DOWN to lower your nose.",
        "down": "All wheels down. Press ENTER to brake.",
        "braking": "Braking... watch your speed drop to zero.",
        "stopped": "Parked and fabulous. Press RIGHT to accelerate.",
        "starting": ("Ready for takeoff! Press UP." if plane.speed >= MAX_PLANE_SPEED
                     else "Accelerating... wait until speed reaches 23."),
        "rising": "Taking off! You will level out at cruising altitude.",
        "crashed": "Oops, a dramatic entrance! Press R to try again.",
    }[plane.state]


@lru_cache(maxsize=1)
def crash_font():
    """Prefer a cursive system font, with an italic fallback on other systems."""
    path = pygame.font.match_font(
        ["snellroundhand", "brushscript", "applechancery", "chancery", "cursive"]
    )
    if path:
        return pygame.font.Font(path, 160)
    return pygame.font.SysFont("serif", 160, italic=True)


def draw_crash_message(surface):
    font = crash_font()
    message = font.render("diva down", True, (255, 20, 147))
    shadow = font.render("diva down", True, (255, 255, 255))
    # Use most of the window width while keeping the cursive proportions.
    width = int(WIDTH * 0.80)
    height = round(message.get_height() * width / message.get_width())
    message = pygame.transform.smoothscale(message, (width, height))
    shadow = pygame.transform.smoothscale(shadow, (width, height))
    rect = message.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 25))
    for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2)):
        surface.blit(shadow, rect.move(dx, dy))
    surface.blit(message, rect)


def draw_scene(surface, plane, sprite, fonts, paused=False):
    title_font, font, small = fonts
    surface.fill(SKY_COLOR)
    for angle in range(0, 360, 30):
        direction = math.radians(angle)
        start = (965 + 58 * math.cos(direction), 183 + 58 * math.sin(direction))
        end = (965 + 72 * math.cos(direction), 183 + 72 * math.sin(direction))
        pygame.draw.line(surface, SUN_COLOR, start, end, 4)
    pygame.draw.circle(surface, SUN_COLOR, (965, 183), 48)
    for x, y in ((100, 175), (370, 300), (815, 280)):
        draw_cloud(surface, x, y)
    for x, y, size in ((230, 150, 9), (730, 185, 8), (710, 365, 12), (70, 350, 8)):
        draw_sparkle(surface, x, y, size, (255, 253, 224))
    pygame.draw.rect(surface, GRASS_COLOR, (0, GRASS_TOP, WIDTH, HEIGHT-GRASS_TOP))
    # Modulo keeps the scenery loop bounded even after a long flight.
    offset = int(plane.x) % TREE_SPACING
    for x in range(-TREE_SPACING-offset, WIDTH+TREE_SPACING, TREE_SPACING):
        draw_tree(surface, x, GRASS_TOP+12)
    pygame.draw.rect(surface, (0, 0, 0), (0, RUNWAY_TOP, WIDTH, 65))
    pygame.draw.line(surface, (255, 240, 163), (0, RUNWAY_TOP), (WIDTH, RUNWAY_TOP), 3)
    for x in range(-offset, WIDTH+TREE_SPACING, TREE_SPACING):
        pygame.draw.rect(surface, (255, 234, 185), (x, RUNWAY_TOP+30, 76, 5))
    plane.draw(surface, sprite)

    pygame.draw.rect(surface, (255, 253, 233), (0, 0, WIDTH, 100))
    surface.blit(title_font.render("Cynthia and Chelsea Airlines", True, INK), (24, 12))
    surface.blit(small.render("A little sunshine on every flight", True, INK), (26, 52))
    for i, label in enumerate((f"SPEED  {plane.speed:.1f}",
                               f"SCORE  {plane.score}",
                               f"LANDINGS  {plane.landings}")):
        surface.blit(font.render(label, True, INK), (530+i*185, 25))
    pygame.draw.rect(surface, (241, 224, 159), (530, 62, 160, 9), border_radius=4)
    pygame.draw.rect(surface, GOLD, (530, 62, max(1, int(160*plane.speed/32)), 9),
                     border_radius=4)
    pygame.draw.rect(surface, (255, 253, 233), (0, 690, WIDTH, 70))
    message = "PAUSED - press Space to continue" if paused else next_instruction(plane)
    surface.blit(font.render(message, True, INK), (24, 699))
    controls = "A/D: flight speed   Space: pause   R: retry   P: save picture   Esc: quit"
    surface.blit(small.render(controls, True, INK), (24, 731))
    if plane.state == "crashed":
        draw_crash_message(surface)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Cynthia and Chelsea Airlines")
    clock = pygame.time.Clock()
    fonts = (pygame.font.Font(None, 34), pygame.font.Font(None, 25),
             pygame.font.Font(None, 21))
    sprite = load_sprite()
    plane = Plane(0, CRUISING_ALTITUDE)
    paused, running = False, True
    while running:
        seconds = min(clock.tick(FPS) / 1000, 0.05)
        save_requested = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r:
                    plane = Plane(0, CRUISING_ALTITUDE, score=plane.score,
                                  landings=plane.landings)
                    paused = False
                elif event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_p:
                    save_requested = True
                elif not paused:
                    plane.handle_key(event.key)
        if not running:
            break
        if not paused:
            plane.move(seconds)
        draw_scene(screen, plane, sprite, fonts, paused)
        if save_requested:
            filename = OUTPUT_DIR / "my_landing.png"
            pygame.image.save(screen, str(filename))
            print(f"Saved {filename}")
        pygame.display.flip()
    crash_font.cache_clear()
    pygame.quit()


if __name__ == "__main__":
    main()
