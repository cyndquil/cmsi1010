"""Sunny Wings: a Flappy Bird game for Cynthia and Chelsea."""

from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import datetime
import json
from pathlib import Path
import random
import ssl
from urllib.request import Request, urlopen

import pygame

WIDTH, HEIGHT = 900, 650
GROUND = 590
BIRD_X = 225
RADIUS = 21
PIPE_WIDTH = 76
GAP = 205
SPEED = 210
SCORES = Path(__file__).with_name("scores.txt")
INK = (84, 62, 34)
YELLOW = (255, 215, 67)
CREAM = (255, 252, 230)


@dataclass
class Pipe:
    x: float
    center: int
    passed: bool = False

    def rectangles(self):
        top = self.center - GAP // 2
        bottom = self.center + GAP // 2
        return (pygame.Rect(round(self.x), 0, PIPE_WIDTH, top),
                pygame.Rect(round(self.x), bottom, PIPE_WIDTH, GROUND - bottom))


def fetch_quote():
    """Fetch a quote without blocking the game window."""
    request = Request(
        "https://thequoteshub.com/api/random-quote?format=json",
        headers={"Accept": "application/json", "User-Agent": "SunnyWings/1.0"},
    )
    try:
        # Some macOS Python installations lack their own certificate bundle.
        system_certificates = Path("/etc/ssl/cert.pem")
        context = ssl.create_default_context(
            cafile=str(system_certificates) if system_certificates.exists() else None
        )
        with urlopen(request, timeout=5, context=context) as response:
            data = json.load(response)
        text = data.get("text")
        author = data.get("author", "Unknown")
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Missing quote text")
        return f'“{text.strip()}” — {author}'
    except (OSError, ValueError, TypeError, AttributeError):
        return "The quote service is unavailable. Take a little breath and fly again!"


def save_score(score, path=SCORES):
    with Path(path).open("a", encoding="utf-8") as output:
        output.write(f"{datetime.now().astimezone().isoformat(timespec='seconds')} | {score}\n")


def best_score(path=SCORES):
    try:
        lines = Path(path).read_text(encoding="utf-8").splitlines()
    except OSError:
        return 0
    scores = [0]
    for line in lines:
        try:
            scores.append(int(line.rsplit(" | ", 1)[1]))
        except (ValueError, IndexError):
            continue
    return max(scores)


class Game:
    def __init__(self):
        self.best = best_score()
        self.reset()
        self.state = "ready"

    def reset(self):
        self.y = GROUND / 2
        self.velocity = 0
        self.pipes = [Pipe(WIDTH + i * 305, random.randint(165, 425))
                      for i in range(3)]
        self.score = 0
        self.quote = "Fetching a little inspiration…"
        self.save_message = ""
        self.future = None
        self.state = "playing"

    def update(self, dt, up=False, down=False):
        if self.state != "playing":
            return
        acceleration = 460 - (1050 if up else 0) + (550 if down else 0)
        self.velocity = max(-285, min(340, self.velocity + acceleration * dt))
        self.y += self.velocity * dt
        bird = pygame.Rect(BIRD_X - RADIUS, round(self.y) - RADIUS,
                           RADIUS * 2, RADIUS * 2)
        for pipe in self.pipes:
            pipe.x -= SPEED * dt
        collision = self.y - RADIUS <= 0 or self.y + RADIUS >= GROUND
        collision |= any(bird.colliderect(rect)
                         for pipe in self.pipes for rect in pipe.rectangles())
        if collision:
            self.state = "over"
            return
        for pipe in self.pipes:
            if not pipe.passed and pipe.x + PIPE_WIDTH < BIRD_X - RADIUS:
                pipe.passed = True
                self.score += 1
        for pipe in self.pipes:
            if pipe.x + PIPE_WIDTH < 0:
                pipe.x = max(p.x for p in self.pipes) + 305
                pipe.center = random.randint(165, 425)
                pipe.passed = False

    def finish(self, executor):
        self.best = max(self.best, self.score)
        try:
            save_score(self.score)
            self.save_message = "Score saved to scores.txt"
        except OSError:
            self.save_message = "Could not save score. Check folder permissions."
        self.future = executor.submit(fetch_quote)


def text(screen, message, size, center, color=INK):
    font = pygame.font.Font(None, size)
    image = font.render(message, True, color)
    screen.blit(image, image.get_rect(center=center))


def wrapped_text(screen, message, area):
    """Fit even a long API quote inside the card."""
    for size in (27, 24, 21, 18):
        font = pygame.font.Font(None, size)
        lines, line = [], ""
        # Split unusually long words so they cannot overflow the card.
        words = []
        for word in message.split():
            while font.size(word)[0] > area.width:
                cut = len(word) - 1
                while font.size(word[:cut])[0] > area.width:
                    cut -= 1
                words.append(word[:cut])
                word = word[cut:]
            words.append(word)
        for word in words:
            candidate = f"{line} {word}".strip()
            if font.size(candidate)[0] > area.width:
                lines.append(line)
                line = word
            else:
                line = candidate
        lines.append(line)
        if len(lines) * font.get_linesize() <= area.height:
            break
    limit = area.height // font.get_linesize()
    if len(lines) > limit:
        lines = lines[:limit]
        lines[-1] = lines[-1][:-3] + "…"
    y = area.y + (area.height - len(lines) * font.get_linesize()) // 2
    for line in lines:
        image = font.render(line, True, INK)
        screen.blit(image, image.get_rect(midtop=(area.centerx, y)))
        y += font.get_linesize()


def draw(screen, game):
    screen.fill((224, 245, 255))
    pygame.draw.circle(screen, (255, 229, 119), (790, 85), 48)
    for x, y in ((100, 100), (405, 155), (650, 65)):
        for dx, dy, radius in ((0, 0, 26), (30, -12, 34), (65, 0, 27)):
            pygame.draw.circle(screen, (255, 255, 255), (x + dx, y + dy), radius)
    for pipe in game.pipes:
        for rect in pipe.rectangles():
            pygame.draw.rect(screen, (255, 218, 95), rect, border_radius=10)
            pygame.draw.rect(screen, (213, 164, 54), rect, 3, border_radius=10)
            lip_y = rect.bottom - 22 if rect.top == 0 else rect.top
            pygame.draw.rect(screen, (255, 239, 155),
                             (rect.x - 5, lip_y, PIPE_WIDTH + 10, 22), border_radius=5)
    pygame.draw.rect(screen, (184, 213, 124), (0, GROUND, WIDTH, HEIGHT - GROUND))
    for x in range(20, WIDTH, 65):
        pygame.draw.circle(screen, (255, 255, 245), (x, 618), 7)
        pygame.draw.circle(screen, YELLOW, (x, 618), 3)
    y = round(game.y)
    pygame.draw.circle(screen, INK, (BIRD_X, y), RADIUS + 2)
    pygame.draw.circle(screen, YELLOW, (BIRD_X, y), RADIUS)
    pygame.draw.ellipse(screen, (255, 242, 160), (BIRD_X - 18, y, 22, 15))
    pygame.draw.polygon(screen, (255, 151, 58),
                        [(BIRD_X + 17, y), (BIRD_X + 33, y + 5), (BIRD_X + 17, y + 10)])
    pygame.draw.circle(screen, INK, (BIRD_X + 8, y - 6), 4)
    pygame.draw.circle(screen, (255, 170, 166), (BIRD_X + 9, y + 7), 5)
    text(screen, f"Score {game.score}    Best {game.best}", 34, (WIDTH // 2, 30))
    if game.state == "playing":
        text(screen, "UP rise   ·   DOWN dive   ·   ESC quit", 23, (450, 566))
        return
    panel = pygame.Rect(125, 125, 650, 400)
    pygame.draw.rect(screen, CREAM, panel, border_radius=28)
    pygame.draw.rect(screen, YELLOW, panel, 4, border_radius=28)
    if game.state == "ready":
        text(screen, "Sunny Wings", 68, (450, 192))
        text(screen, "Cynthia & Chelsea", 32, (450, 245))
        text(screen, "A little sunshine. A lot of flapping.", 29, (450, 302))
        text(screen, "Hold UP to rise and DOWN to dive.", 29, (450, 355))
        text(screen, "Fly through the gaps to earn points!", 27, (450, 393))
        text(screen, "ENTER to fly  ·  ESC to quit", 31, (450, 465))
    else:
        text(screen, "Oopsie, birdie!", 58, (450, 180))
        text(screen, f"Final score: {game.score}    Best: {game.best}", 33, (450, 233))
        wrapped_text(screen, game.quote, pygame.Rect(160, 275, 580, 155))
        text(screen, game.save_message, 22, (450, 451))
        text(screen, "R or ENTER to try again  ·  ESC to quit", 28, (450, 492))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Sunny Wings | Cynthia & Chelsea")
    clock = pygame.time.Clock()
    executor = ThreadPoolExecutor(max_workers=1)
    game = Game()
    running = True
    try:
        while running:
            dt = min(clock.tick(60) / 1000, 0.04)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key in (pygame.K_RETURN, pygame.K_r) and game.state != "playing":
                        game.reset()
            if not running:
                break
            keys = pygame.key.get_pressed()
            previous = game.state
            game.update(dt, keys[pygame.K_UP], keys[pygame.K_DOWN])
            if previous == "playing" and game.state == "over":
                game.finish(executor)
            if game.future is not None and game.future.done():
                game.quote = game.future.result()
                game.future = None
            draw(screen, game)
            pygame.display.flip()
    finally:
        executor.shutdown(wait=False, cancel_futures=True)
        pygame.quit()


if __name__ == "__main__":
    main()
