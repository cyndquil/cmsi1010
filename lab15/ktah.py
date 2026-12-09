"""K'tah: a bunny escapes eight foxes. Drawn with Pygame, no assets needed."""
from dataclasses import dataclass
import math
from pathlib import Path
import random

import pygame

WIDTH, HEIGHT = 1000, 720
HUD_HEIGHT = 80
FPS = 60
UNFREEZE = pygame.USEREVENT + 1
REMOVE_SCARECROW = pygame.USEREVENT + 2
SAFE_ZONE = pygame.Rect(0, HUD_HEIGHT, 110, HEIGHT - HUD_HEIGHT)
OUTPUT_DIR = Path(__file__).resolve().parent


@dataclass
class Agent:
    x: float
    y: float
    radius: int
    speed: float
    color: tuple

    def move_towards(self, target, dt):
        dx, dy = target[0] - self.x, target[1] - self.y
        distance = math.hypot(dx, dy)
        if distance > 3:
            step = min(self.speed * dt, distance)
            self.x += dx / distance * step
            self.y += dy / distance * step

    def is_collided_with(self, other):
        return math.hypot(self.x - other.x, self.y - other.y) < (
            self.radius + other.radius
        )

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (self.x, self.y), self.radius)


@dataclass
class Player(Agent):
    x: float = WIDTH / 2
    y: float = HEIGHT / 2
    radius: int = 19
    speed: float = 300
    color: tuple = (255, 248, 251)

    def teleport(self, pos):
        self.x = max(self.radius, min(WIDTH - self.radius, pos[0]))
        self.y = max(HUD_HEIGHT + self.radius, min(HEIGHT - self.radius, pos[1]))

    def is_caught_by_any_of(self, zombies):
        return any(self.is_collided_with(zombie) for zombie in zombies)

    def draw(self, surface):
        x, y, r = round(self.x), round(self.y), self.radius
        for offset in (-r // 2, r // 2):
            pygame.draw.ellipse(surface, self.color, (x + offset - 5, y - 2*r, 11, 30))
            pygame.draw.ellipse(surface, (248, 168, 195), (x + offset - 2, y - 2*r + 5, 5, 18))
        super().draw(surface)
        for offset in (-7, 7):
            pygame.draw.circle(surface, (75, 51, 65), (x + offset, y - 3), 2)
            pygame.draw.circle(surface, (249, 181, 205), (x + offset * 2, y + 5), 3)
        pygame.draw.circle(surface, (220, 117, 154), (x, y + 3), 3)


@dataclass
class Zombie(Agent):
    radius: int = 20
    speed: float = 110
    color: tuple = (217, 128, 66)

    def draw(self, surface):
        # These zombie agents are foxes in this version of the game.
        x, y, r = round(self.x), round(self.y), self.radius
        for side in (-1, 1):
            pygame.draw.polygon(surface, self.color, [
                (x + side*r, y), (x + side*r, y - r - 8), (x, y - r//2)
            ])
        super().draw(surface)
        pygame.draw.ellipse(surface, (255, 240, 213), (x-r+4, y, 2*r-8, r-2))
        for offset in (-r//3, r//3):
            pygame.draw.circle(surface, (65, 43, 40), (x+offset, y-3), 2)
        pygame.draw.circle(surface, (65, 43, 40), (x, y+5), 3)


class Game:
    def __init__(self, seed=None):
        self.rng = random.Random(seed)
        self.player = Player()
        self.zombies = []
        for _ in range(8):
            radius = self.rng.randint(12, 30)
            # Begin outside the safe zone and away from the player.
            while True:
                x = self.rng.randint(SAFE_ZONE.right + radius, WIDTH-radius)
                y = self.rng.randint(HUD_HEIGHT + radius + 10, HEIGHT-radius)
                if math.hypot(x-self.player.x, y-self.player.y) > 180:
                    break
            self.zombies.append(Zombie(
                x=x, y=y, radius=radius, speed=self.rng.uniform(75, 135),
                color=self.rng.choice([(215, 122, 65), (193, 101, 65),
                                       (227, 151, 90), (167, 108, 84)]),
            ))
        self.health = 100
        self.damage_cooldown = 0
        self.elapsed = 0
        self.frozen = False
        self.scarecrow = None
        self.safe_started = None
        self.safe_active = True
        self.pickup = None
        self.pickup_remaining = 0
        self.next_pickup = self.rng.uniform(5, 8)
        self.game_over = False

    def handle_event(self, event):
        if event.type == UNFREEZE:
            self.frozen = False
        elif event.type == REMOVE_SCARECROW:
            self.scarecrow = None
        elif not self.game_over:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.player.teleport(event.pos)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_f and not self.frozen:
                    self.frozen = True
                    pygame.time.set_timer(UNFREEZE, 5000, loops=1)
                elif event.key == pygame.K_s and self.scarecrow is None:
                    self.scarecrow = self.player.x, self.player.y
                    pygame.time.set_timer(REMOVE_SCARECROW, 5000, loops=1)

    def update(self, dt, mouse_pos):
        if self.game_over:
            return
        self.elapsed += dt
        self.damage_cooldown = max(0, self.damage_cooldown - dt)
        self.player.move_towards(mouse_pos, dt)
        self.player.teleport((self.player.x, self.player.y))

        in_safe_zone = self.player.x - self.player.radius < SAFE_ZONE.right
        if self.safe_active and in_safe_zone and self.safe_started is None:
            self.safe_started = self.elapsed
        if self.safe_started is not None and self.elapsed - self.safe_started >= 30:
            self.safe_active = False

        target = self.scarecrow if self.scarecrow is not None else (
            self.player.x, self.player.y
        )
        for zombie in self.zombies:
            zombie.speed = min(240, zombie.speed + 0.8 * dt)
            if not self.frozen:
                zombie.move_towards(target, dt)
            # The entire enemy circle stays outside the active safe strip.
            if self.safe_active:
                zombie.x = max(SAFE_ZONE.right + zombie.radius, zombie.x)
            zombie.x = max(zombie.radius, min(WIDTH-zombie.radius, zombie.x))
            zombie.y = max(HUD_HEIGHT+zombie.radius+8,
                           min(HEIGHT-zombie.radius, zombie.y))

        if (not (self.safe_active and in_safe_zone)
                and self.damage_cooldown == 0
                and self.player.is_caught_by_any_of(self.zombies)):
            self.health = max(0, self.health - 20)
            self.damage_cooldown = 1.0
            if self.health == 0:
                self.game_over = True
                return

        self.next_pickup -= dt
        if self.pickup is None and self.next_pickup <= 0:
            self.pickup = (self.rng.randint(140, WIDTH-30),
                           self.rng.randint(HUD_HEIGHT+40, HEIGHT-30))
            self.pickup_remaining = 5.0
            self.next_pickup = self.rng.uniform(6, 10)
        if self.pickup is not None:
            self.pickup_remaining -= dt
            if math.hypot(self.player.x-self.pickup[0],
                          self.player.y-self.pickup[1]) < self.player.radius+12:
                self.health = min(100, self.health+20)
                self.pickup = None
            elif self.pickup_remaining <= 0:
                self.pickup = None

    def draw(self, surface, font):
        surface.fill((225, 240, 218))
        # A repeating meadow pattern is stable from frame to frame.
        for x in range(145, WIDTH, 95):
            for y in range(130, HEIGHT, 95):
                pygame.draw.circle(surface, (249, 216, 227), (x, y), 4)
                pygame.draw.circle(surface, (255, 244, 186), (x+18, y+32), 3)
        safe_color = (188, 224, 199) if self.safe_active else (209, 209, 199)
        pygame.draw.rect(surface, safe_color, SAFE_ZONE)
        font.render_to(surface, (10, 100), "SAFE" if self.safe_active else "CLOSED", (62, 90, 74))
        if self.safe_active:
            seconds = 30 if self.safe_started is None else max(0, math.ceil(
                30 - (self.elapsed-self.safe_started)))
            font.render_to(surface, (10, 128), f"{seconds}s", (62, 90, 74))
        if self.pickup is not None:
            x, y = self.pickup
            pygame.draw.circle(surface, (255, 246, 231), (x, y), 14)
            pygame.draw.rect(surface, (227, 99, 139), (x-3, y-9, 6, 18))
            pygame.draw.rect(surface, (227, 99, 139), (x-9, y-3, 18, 6))
        if self.scarecrow is not None:
            x, y = self.scarecrow
            pygame.draw.line(surface, (130, 84, 49), (x, y-15), (x, y+22), 4)
            pygame.draw.line(surface, (130, 84, 49), (x-16, y), (x+16, y), 4)
            pygame.draw.circle(surface, (249, 215, 111), (x, y-16), 10)
        for zombie in self.zombies:
            zombie.draw(surface)
            if self.frozen:
                pygame.draw.circle(surface, (116, 180, 235), (zombie.x, zombie.y), zombie.radius+4, 2)
        self.player.draw(surface)
        pygame.draw.rect(surface, (255, 247, 250), (0, 0, WIDTH, HUD_HEIGHT))
        font.render_to(surface, (18, 14), "BUNNY MEADOW  |  K'tah", (110, 53, 80))
        font.render_to(surface, (450, 14), f"Health: {self.health}    Time: {int(self.elapsed)}s", (110, 53, 80))
        font.render_to(surface, (18, 46), "Mouse: move  Click: teleport  F: freeze  S: scarecrow  R: restart  Esc: quit", (89, 95, 82))
        if self.game_over:
            box = pygame.Rect(WIDTH//2-230, HEIGHT//2-65, 460, 130)
            pygame.draw.rect(surface, (255, 241, 246), box, border_radius=20)
            pygame.draw.rect(surface, (192, 111, 145), box, 3, border_radius=20)
            font.render_to(surface, (box.x+135, box.y+32), "GAME OVER", (186, 49, 87))
            font.render_to(surface, (box.x+90, box.y+72), "Press R to try again", (110, 53, 80))


def main():
    import pygame.freetype
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("K'tah - Bunny Meadow")
    font = pygame.freetype.SysFont("Arial", 20)
    clock = pygame.time.Clock()
    game = Game()
    running = True
    while running:
        dt = min(clock.tick(FPS)/1000, 0.05)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                pygame.time.set_timer(UNFREEZE, 0)
                pygame.time.set_timer(REMOVE_SCARECROW, 0)
                pygame.event.clear([UNFREEZE, REMOVE_SCARECROW])
                game = Game()
            else:
                game.handle_event(event)
        game.update(dt, pygame.mouse.get_pos())
        game.draw(screen, font)
        pygame.display.flip()
    pygame.time.set_timer(UNFREEZE, 0)
    pygame.time.set_timer(REMOVE_SCARECROW, 0)
    pygame.quit()


if __name__ == "__main__":
    main()
