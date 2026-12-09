"""Recursive Mondrian-style art, with settings and a circle experiment.

Based on Max Halford's idea: https://maxhalford.github.io/blog/mondrian/
"""
import random
from pathlib import Path

import pygame

WIDTH, HEIGHT = 1000, 700
DEPTH = 5
PADDING_RATIO = 0.05
LINE_WIDTH = 5
BLACK = (25, 20, 25)
PALETTES = {
    # Repeating white makes it more likely to be chosen.
    "classic": ["white"] * 4 + ["black", "red", "blue", "yellow"],
    "pastel": ["#fff7fb"] * 4 + ["#f4a7c5", "#b9d9f5", "#ffe79b", "#cebbed"],
}
OUTPUT_DIR = Path(__file__).resolve().parent


def draw_and_split(surface, rect, depth, colors, padding, line_width,
                   circles=False, rng=None):
    """Split the longer side recursively, drawing each final region."""
    rng = random if rng is None else rng
    x_padding, y_padding = padding
    if (depth <= 0 or rect.width < 2 * x_padding
            or rect.height < 2 * y_padding):
        color = pygame.Color(rng.choice(colors))
        if circles:
            # A circle fits inside each region, leaving background between them.
            radius = max(1, min(rect.width, rect.height) // 2)
            pygame.draw.circle(surface, color, rect.center, radius)
            pygame.draw.circle(surface, BLACK, rect.center, radius,
                               min(line_width, radius))
        else:
            pygame.draw.rect(surface, color, rect)
            pygame.draw.rect(surface, BLACK, rect, line_width)
        return

    if rect.width > rect.height:
        split = rng.randint(rect.left + x_padding, rect.right - x_padding)
        first = pygame.Rect(rect.left, rect.top, split - rect.left, rect.height)
        second = pygame.Rect(split, rect.top, rect.right - split, rect.height)
    else:
        split = rng.randint(rect.top + y_padding, rect.bottom - y_padding)
        first = pygame.Rect(rect.left, rect.top, rect.width, split - rect.top)
        second = pygame.Rect(rect.left, split, rect.width, rect.bottom - split)

    for child in (first, second):
        draw_and_split(surface, child, depth - 1, colors, padding,
                       line_width, circles, rng)


def draw_scene(surface, depth=DEPTH, padding_ratio=PADDING_RATIO,
               line_width=LINE_WIDTH, palette="classic", circles=False,
               seed=None):
    """Draw a painting; a seed makes comparisons repeatable."""
    width, height = surface.get_size()
    padding = (max(1, int(width * padding_ratio)),
               max(1, int(height * padding_ratio)))
    surface.fill(PALETTES[palette][0])
    draw_and_split(surface, surface.get_rect(), depth, PALETTES[palette],
                   padding, line_width, circles, random.Random(seed))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    depth, padding, line_width = DEPTH, PADDING_RATIO, LINE_WIDTH
    palette, circles = "classic", False
    seed = random.randrange(1_000_000)

    def redraw():
        draw_scene(screen, depth, padding, line_width, palette, circles, seed)
        pygame.display.set_caption(
            f"Piet | depth {depth}, padding {padding:.0%}, line {line_width} | "
            "Click/R: new | Up/Down: depth | [/]: line | ,/.: padding | "
            "P: palette | C: circles | S: save | Esc: quit"
        )
        pygame.display.flip()

    redraw()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                seed = random.randrange(1_000_000)
                redraw()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_s:
                    filename = OUTPUT_DIR / "my_painting.png"
                    pygame.image.save(screen, str(filename))
                    print(f"Saved {filename}")
                else:
                    if event.key == pygame.K_r:
                        seed = random.randrange(1_000_000)
                    elif event.key == pygame.K_UP:
                        depth = min(10, depth + 1)
                    elif event.key == pygame.K_DOWN:
                        depth = max(0, depth - 1)
                    elif event.key == pygame.K_LEFTBRACKET:
                        line_width = max(1, line_width - 1)
                    elif event.key == pygame.K_RIGHTBRACKET:
                        line_width = min(15, line_width + 1)
                    elif event.key == pygame.K_COMMA:
                        padding = max(0.02, round(padding - 0.01, 2))
                    elif event.key == pygame.K_PERIOD:
                        padding = min(0.20, round(padding + 0.01, 2))
                    elif event.key == pygame.K_p:
                        palette = "pastel" if palette == "classic" else "classic"
                    elif event.key == pygame.K_c:
                        circles = not circles
                    else:
                        continue
                    redraw()
        clock.tick(60)
    pygame.quit()


if __name__ == "__main__":
    main()
